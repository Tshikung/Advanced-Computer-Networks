"""NAC decision engine: maps device attributes to VLAN/action."""
from dataclasses import dataclass
import pandas as pd
import config as C

@dataclass
class Device:
    name: str
    registered: bool
    role: str            # staff | student | admin | privileged | guest | unknown
    compliant: bool      # AV up to date, patched, disk encrypted...
    mfa: bool = False
    guest_sponsored: bool = False

def decide(d: Device):
    if not d.compliant and d.registered:
        return "QUARANTINE", "remediate; restricted access (posture fail)"
    if not d.registered:
        if d.guest_sponsored or d.role == "guest":
            return "GUEST", "internet only, client isolation, captive portal, time-limited"
        return "GUEST", "unknown device: captive portal / registration, no internal access"
    if d.role == "privileged":
        return ("ADMIN", "privileged access (jump host, MFA)") if d.mfa else ("QUARANTINE", "privileged role without MFA denied")
    return {"admin": "ADMIN", "staff": "STAFF", "student": "STUDENT"}.get(d.role, "GUEST"), "802.1X authenticated"

CASES = [
    (Device("staff-laptop", True, "staff", True), "STAFF"),
    (Device("student-phone", True, "student", True), "STUDENT"),
    (Device("unknown-laptop", False, "unknown", True), "GUEST"),
    (Device("visitor-phone", False, "guest", True, guest_sponsored=True), "GUEST"),
    (Device("infected-pc", True, "staff", False), "QUARANTINE"),
    (Device("netadmin-pc", True, "privileged", True, mfa=True), "ADMIN"),
    (Device("netadmin-no-mfa", True, "privileged", True, mfa=False), "QUARANTINE"),
]
def run_tests():
    rows = []
    for d, exp in CASES:
        vlan_name, why = decide(d)
        rows.append({"device": d.name, "assigned_zone": vlan_name, "vlan": C.ZONES[vlan_name]["vlan"],
                     "expected": exp, "result": "PASS" if vlan_name == exp else "FAIL", "reason": why})
    return pd.DataFrame(rows)
