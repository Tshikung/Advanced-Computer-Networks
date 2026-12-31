"""Zone-based firewall policy: default deny, ordered rules, test harness."""
import itertools, pandas as pd

# (src_zone, dst_zone, service, action): first match wins. EDIT to your design (least privilege).
POLICY = [
    ("ADMIN",   "SERVERS", "https", "allow"),
    ("ADMIN",   "SERVERS", "ssh",   "allow"),
    ("ADMIN",   "MGMT",    "ssh",   "allow"),
    ("STAFF",   "SERVERS", "https", "allow"),
    ("STAFF",   "SERVERS", "dns",   "allow"),
    ("STUDENT", "SERVERS", "https", "allow"),     # e.g. LMS/portal only
    ("STUDENT", "SERVERS", "dns",   "allow"),
    ("RESEARCH","SERVERS", "https", "allow"),
    ("RESEARCH","SERVERS", "ssh",   "allow"),
    ("GUEST",   "INTERNET","https", "allow"),
    ("GUEST",   "INTERNET","dns",   "allow"),
    ("STAFF",   "INTERNET","https", "allow"),
    ("STUDENT", "INTERNET","https", "allow"),
    ("QUARANTINE","SERVERS","dns",  "allow"),     # remediation only (adjust)
    ("*",       "*",       "*",     "deny"),      # default deny
]
SERVICES = ["https", "ssh", "dns", "smb", "rdp", "telnet"]
ZONES = ["ADMIN","STAFF","STUDENT","RESEARCH","SERVERS","GUEST","QUARANTINE","MGMT","INTERNET"]

def evaluate(src, dst, svc):
    for s, d, v, a in POLICY:
        if s in (src, "*") and d in (dst, "*") and v in (svc, "*"):
            return a
    return "deny"

def full_matrix():
    rows = [{"src": s, "dst": d, "service": v, "action": evaluate(s, d, v)}
            for s, d, v in itertools.product(ZONES, ZONES, SERVICES) if s != d]
    return pd.DataFrame(rows)

# Security test cases the policy MUST satisfy (expected action)
TESTS = [
    ("GUEST", "SERVERS", "https", "deny"),
    ("GUEST", "ADMIN", "rdp", "deny"),
    ("STUDENT", "SERVERS", "ssh", "deny"),
    ("STUDENT", "RESEARCH", "smb", "deny"),
    ("STUDENT", "MGMT", "ssh", "deny"),
    ("STAFF", "SERVERS", "https", "allow"),
    ("ADMIN", "MGMT", "ssh", "allow"),
    ("QUARANTINE", "SERVERS", "https", "deny"),
    ("ANY", "ANY", "telnet", "deny"),
]
def run_tests():
    out = []
    for s, d, v, exp in TESTS:
        if s == "ANY":
            got = "deny" if all(evaluate(a, b, v) == "deny" for a in ZONES for b in ZONES if a != b) else "allow"
        else:
            got = evaluate(s, d, v)
        out.append({"src": s, "dst": d, "service": v, "expected": exp, "actual": got, "result": "PASS" if got == exp else "FAIL"})
    return pd.DataFrame(out)
