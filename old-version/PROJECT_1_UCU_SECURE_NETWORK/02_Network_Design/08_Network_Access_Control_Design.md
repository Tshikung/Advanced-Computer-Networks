# 08 – Network Access Control (NAC) Design

**Status:** Proposed (draft v0.1)  |  **Satisfies:** FR-12, FR-08, NFR-06, NFR-10  |  **Exam ref:** Q1(b), Q1(e)

## 1. NAC Architecture
| Component | Function | Location |
|---|---|---|
| Supplicant | 802.1X client on endpoint (OS built-in) | Endpoints |
| Authenticator | Access switches and WLC/APs enforcing port/SSID access | Access layer |
| Authentication server | RADIUS (candidate: FreeRADIUS / Microsoft NPS / Cisco ISE – decision D-09) | SECOPS VLAN 15; replicas at Mbale/Gulu |
| Identity store | Active Directory (users/computers) + local registration DB for BYOD/guests | SERVERS |
| Certificate authority | Issues machine/user certs for EAP-TLS | SERVERS (internal PKI) |
| Policy engine | Maps identity + device state → VLAN / ACL | RADIUS policy |
| Captive portal | Guest and BYOD registration | ONBOARD VLAN 91 / DMZ |
| Remediation | Patch/AV servers, instructions page | QUARANTINE VLAN 90 |
| CoA | RADIUS Change-of-Authorization to move device between VLANs after alert | RADIUS ↔ switch/WLC |

## 2. Authentication Methods
| Device type | Method | Notes |
|---|---|---|
| Managed staff PCs | 802.1X **EAP-TLS** (machine cert) | Strongest; MFA not needed on wired for machine auth |
| Staff user logon on BYOD | 802.1X PEAP-MSCHAPv2 or EAP-TLS via onboarding | Credentials against AD |
| Student devices | 802.1X PEAP-MSCHAPv2 (student AD/LDAP) wireless "UCU-Students"; wired in labs via lab machine accounts | Server certificate validation enforced |
| Printers/IoT/instruments | **MAB** (MAC auth) restricted to device VLAN/ACL | MAC lists in registered DB; limited ports |
| Guest | Captive portal (web auth), sponsor or self-registered, time-limited | No 802.1X |
| Privileged devices | EAP-TLS + MFA at jump host | See §4.5 |

## 3. Wired and Wireless Flow
```
Device connects (switch port / SSID)
        │
  Has 802.1X supplicant? ── yes ─► RADIUS authenticates (cert / AD)
        │                                    │
        no                          Authenticated? ─ no ─► ONBOARD VLAN 91 (or deny)
        │                                    │ yes
  Known MAC (MAB)? ── yes ─► device-class VLAN/ACL        │
        │                                    ▼
        no                         Posture check (agent/portal)
        │                                    │
  Wireless guest SSID? ─ yes ─► GUEST VLAN 100 (portal)    ├─ compliant ─► role VLAN (ADMIN/STAFF/LAB/STUDENT/RESEARCH)
        │                                    └─ non-compliant ─► QUARANTINE VLAN 90
        no ─► ONBOARD VLAN 91
```

## 4. Handling of Required Device Categories (FR-12)
### 4.1 Staff devices
- Domain-joined managed device: EAP-TLS → VLAN assigned by AD group (ADMIN, STAFF, RESEARCH) via RADIUS attributes (Tunnel-Type 13, Medium-Type 6, Private-Group-ID).
- Posture: OS patched, endpoint protection running, firewall enabled, disk encryption (staff), no blacklisted software.
- Personal staff devices: onboarding via portal → restricted STAFF-BYOD profile (Internet + web apps only).

### 4.2 Student devices
- Authenticate with student credentials; placed in STUDENT (50) or ACCOM (110) by location/SSID; labs (40) by machine account/port profile.
- Lightweight posture (OS version/AV via portal check or attestation) – full agent not mandatory for BYOD [D-10].
- Policy: Internet + LMS/portal; no access to ADMIN/SERVERS except allowed services.

### 4.3 Unregistered devices
- Unknown MAC and no valid credentials → **ONBOARD VLAN 91**.
- Only DNS/DHCP/registration portal allowed (FW-041).
- User registers device (login → device recorded → certificate/profile pushed for BYOD where supported) → CoA → proper VLAN.
- Registration expires after defined period (design target: academic semester for students) [to validate].
- No registration within time limit → port/session removed; alert if repeated.

### 4.4 Guest devices
- SSID "UCU-Guest" open/OWE with captive portal; terms acceptance + sponsor or self-registration (phone/email/voucher).
- GUEST VLAN 100, Internet only (FW-032–034); client isolation; bandwidth cap; session/time limit; separate DHCP/DNS.
- Logs retained for accountability (privacy/retention rules to be confirmed – Doc 06 §5, item 8).
- Wired guest ports (library/visitor rooms) assigned to VLAN 100 statically or via MAB deny→guest.

### 4.5 Infected or non-compliant devices
| Trigger | Detection source | Action |
|---|---|---|
| Fails posture (no AV, out-of-date OS) | NAC posture check | Move to VLAN 90 (QUARANTINE) |
| IDS/IPS or SIEM alert (malware C2, scanning, worm behaviour) | SIEM → API / RADIUS CoA | Quarantine immediately; notify SOC |
| AV/EDR detects infection | Endpoint agent | Quarantine via CoA |
| Rogue DHCP/ARP spoof | Switch security (DHCP snooping/DAI) | Port err-disable + alert |
Quarantine behaviour: only remediation server, DNS, DHCP; web redirect to "device blocked" page with instructions; after remediation + re-scan, CoA returns device to correct role VLAN; repeated quarantine → case opened by ICT.

### 4.6 Devices requiring privileged access
- Dedicated, ICT-owned, managed administration workstations (PAWs) with EAP-TLS machine certificate.
- Placed on MGMT access ports / restricted VLAN; reach network devices only via **jump host** in MGMT.
- MFA (TOTP/hardware token) on jump host and device AAA (TACACS+/RADIUS).
- Personal devices **never** granted MGMT access, even over VPN.
- All privileged sessions logged (commands where supported); account reviews periodic.

## 5. NAC Decision Matrix
| Device state | Identity | Posture | VLAN / policy | Internet | Internal services |
|---|---|---|---|---|---|
| Managed staff PC | AD machine cert | Pass | ADMIN/STAFF/RESEARCH by group | Filtered | Role-based |
| Managed staff PC | AD cert | Fail | QUARANTINE (90) | Remediation only | None |
| Staff BYOD | AD user, registered | Pass | STAFF-BYOD (STAFF zone, limited ACL) | Yes | Web apps only |
| Student device | Student account | Pass/not checked | STUDENT / ACCOM | Filtered | LMS/portal |
| Student device | Student account | Fail | QUARANTINE | Remediation only | None |
| Lab PC | Machine account / port profile | Pass | LAB (40) | Filtered | Lab services |
| Printer/IoT | MAC in registry | n/a | Device VLAN/ACL or STAFF-printer ACL | No | Print/spool only |
| Unregistered | Unknown | n/a | ONBOARD (91) | No | Portal only |
| Guest | Portal-registered | n/a | GUEST (100) | Yes | None |
| Privileged admin PC | Cert + MFA | Strict pass | MGMT via jump | Restricted | Management only |
| Infected device | Any | Alert | QUARANTINE (90) via CoA | No | Remediation only |

## 6. Implementation Plan (phased)
| Phase | Scope | Activities | Exit criterion |
|---|---|---|---|
| 0 | Prepare | Inventory devices; build AD groups; deploy PKI and RADIUS; define VLAN/role mappings | Servers up, test group working |
| 1 | **Monitor mode** (open/log-only) | 802.1X in monitor on pilot switches; collect results; fix supplicants | Known-exceptions list documented |
| 2 | Wireless first | Enable 802.1X SSIDs for staff/student; guest portal live | Pilot users connect with correct VLAN |
| 3 | Wired – staff and labs | Enforce on staff/lab ports; MAB for printers/IoT | Exceptions managed |
| 4 | Posture and quarantine | Enable posture, quarantine VLAN, CoA from SIEM | Test device correctly quarantined and released |
| 5 | Remaining campuses/buildings | Repeat template at Mbale, Gulu | Same results |
| 6 | Operate | Reports, review exceptions, certificate renewals | Ongoing |
Rollout order: Kampala pilot → Mbale → Gulu. **Fail-open vs fail-closed:** user ports fail to the ONBOARD VLAN (not trusted VLANs) if RADIUS is unreachable; critical ports (servers, APs, uplinks) are not 802.1X-controlled, protected by physical/port security instead (D-11).

## 7. Switch/WLC Configuration Elements
`aaa new-model` · `dot1x system-auth-control` · per-port `authentication order dot1x mab`, `authentication priority`, `authentication host-mode multi-auth` (or multi-domain for phones) · `authentication event fail action authorize vlan 91` · `authentication event server dead action authorize vlan 91` · RADIUS server group + CoA client · DHCP snooping/DAI as in file 04 · WLC: WPA2/WPA3-Enterprise SSIDs, AAA override, guest SSID with web auth.

## 8. Packet Tracer Scope
PT can show: RADIUS (AAA) server, 802.1X on switches (version-dependent), dynamic VLAN mapping in a simple form, a guest VLAN with ACL, and a manual quarantine VLAN assignment. Full posture checks and captive portal are **documented design only** (limitation).

## 9. Open Questions
Existing identity directory, endpoint management, and NAC products (Doc 02/06); BYOD policy; registration lifetime; legal/privacy rules for guest logs.
