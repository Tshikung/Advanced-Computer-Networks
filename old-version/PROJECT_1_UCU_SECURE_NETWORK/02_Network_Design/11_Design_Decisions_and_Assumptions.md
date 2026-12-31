# 11 – Design Decisions and Assumptions

**Status:** Proposed (draft v0.1)  |  Extends `06_Design_Assumptions_and_Constraints.md` (A-01…A-08)
Rule: nothing here is stated as a verified UCU fact. Each item must be validated or consciously accepted.

## 1. Assumptions (continuing A-01…A-08)
| ID | Assumption | Impact if wrong | Validation |
|---|---|---|---|
| A-09 | Kampala is the hub hosting central services (primary AD/RADIUS, SIEM, ERP, LMS, DNS). | Re-centre services; update flows in 06, 09 | Ask ICT which campus hosts services |
| A-10 | Kampala has two ISP links; Mbale and Gulu have a primary plus backup link (second ISP or cellular). | Failover design (05) changes | Confirm WAN providers/contracts |
| A-11 | Address space 10.0.0.0/8 is free to use and /16 per campus is sufficient. | Renumbering or NAT | Check current addressing |
| A-12 | Sizes /23 (student, accommodation), /22 (guest), /24 (others) are adequate. | Subnet exhaustion | Get device counts |
| A-13 | Active Directory (or equivalent LDAP) exists or can be built for identity. | NAC/VPN auth redesign | Confirm identity system |
| A-14 | The case's "public Wi-Fi" = guest SSID; student/staff Wi-Fi are separate SSIDs. | WLAN redesign | Confirm WLAN |
| A-15 | Open-source tools (Suricata, Wazuh/ELK, FreeRADIUS) are acceptable where commercial products are unavailable. | BOM changes | Budget/procurement policy |
| A-16 | Packet Tracer (or equivalent) is the simulator; some security functions can only be simulated partially (extends A-08). | Evidence plan changes | Confirm tool with supervisor/lecturer |
| A-17 | Inter-campus bandwidth is sufficient for tunnel + central services; no measurements exist. | Breakout (05 §4) changes | Measure |
| A-18 | No quantitative uptime, RTO/RPO or throughput targets are given; none are claimed. | – | Stakeholder workshop (Doc 02 §4) |

## 2. Design Decision Log
| ID | Decision | Alternatives considered | Reason | Trade-off / risk | Req. link |
|---|---|---|---|---|---|
| D-01 | **VLAN-based segmentation with firewall enforcement** (not VLANs alone) | VLANs only; physical separation; full micro-segmentation | VLANs alone do not enforce policy (Doc 03 §4); micro-segmentation is premature without app map | Firewall load; rule complexity | FR-02/04 |
| D-02 | **GRE over IPsec** with OSPF between campuses | Crypto map only; DMVPN; MPLS leased lines | Dynamic routing/failover; supported in PT | MTU overhead; keys/cert management | FR-06, NFR-01/03 |
| D-03 | **Full-mesh of three tunnels** | Hub-and-spoke | Survives loss of one link; only three sites | More tunnels to manage | NFR-03 |
| D-04 | **Single HA NGFW pair per campus** doing edge + zone enforcement | Separate edge and internal firewalls | Simpler, fewer devices, east-west inspection | Throughput bottleneck – split later if needed | FR-04/05, NFR-05 |
| D-05 | **Hybrid Internet breakout**: central for ADMIN/STAFF/RESEARCH, local for GUEST/STUDENT | All central; all local | Central inspection for sensitive users, saves WAN for bulk | Needs bandwidth data | NFR-05 |
| D-06 | **Same VLAN IDs, different subnets per campus** | Unique VLAN IDs per campus | Easier operation and documentation (A-02) | None significant | NFR-06 |
| D-07 | Client isolation on student/guest wireless; consider PVLAN in labs | Allow peer traffic | Limits malware spread | Some peer apps (printing, casting) break | FR-04 |
| D-08 | Remote access: IKEv2/IPsec **or** TLS VPN with MFA, no split tunnel for privileged roles | Clientless only; no remote access | FR-07 and risk reduction | User support effort | FR-07 |
| D-09 | RADIUS-based NAC; product TBD (FreeRADIUS/NPS/ISE) | Port-security only; no NAC | Standards-based 802.1X/MAB, vendor-flexible | Complexity; certificate lifecycle | FR-12 |
| D-10 | Light posture for student BYOD, strict posture for staff/admin | Strict for everyone | Usability (NFR-10) vs security balance | Student devices less assured – compensated by zone restrictions | FR-12 |
| D-11 | 802.1X failure → ONBOARD VLAN, not trusted VLAN; infrastructure ports not 802.1X | Fail-open to user VLAN | Avoid bypass of controls | Outage of RADIUS affects users – replicas at branches | FR-12, NFR-03 |
| D-12 | Candidate open-source security stack (Suricata, Wazuh/ELK) | Commercial NGFW/SIEM only | Cost, lab feasibility (A-15) | Staff skills, support | FR-09–13 |
| D-13 | IDS first (alert-only) then enable IPS blocking per rule after tuning | Immediate IPS | Avoid false-positive outages | Slightly slower protection | FR-09 |
| D-14 | TLS inspection only for Internet-bound traffic where policy permits | Full decryption; none | Privacy and performance | Reduced visibility of encrypted threats | FR-09 |
| D-15 | Management in dedicated VLAN 10, reached only via jump host + MFA | Management from user VLANs | Protects control plane | Extra admin step | FR-08, NFR-08 |
| D-16 | OSPF multi-area with campus summaries | Single area; EIGRP; static | Scalability and standard-based interoperability | Slightly more config | NFR-04/09 |
| D-17 | Centralized SIEM at Kampala with local collectors | Per-campus SIEMs | Single view, auditability | WAN dependency – buffered collectors | FR-13 |

## 3. Constraints Carried Forward
Two-week exam window · no live network access · no device inventory · unknown user counts/bandwidth/budget · simulator limits · Turnitin similarity ≤ 20% · report formatting (Trebuchet MS 12 pt, 1.5 spacing, justified; IEEE/Harvard) · individual contribution must be demonstrable (Exam Instructions 3, 5).

## 4. Known Limitations of This Design Phase
- Product models, throughput and licensing are not selected – quantities in file 10 are logical and to be validated.
- Port numbers are typical defaults, not confirmed application dependencies.
- No measured failover times, throughput or latency yet (Phase 04).
- IDS/NAC functions that Packet Tracer cannot run will be shown as design/sample evidence only and labelled as such.

## 5. Open Questions for Stakeholders (carried from Docs 02 and 06)
1. Which campus hosts shared services? 2. Departmental servers: central or distributed? 3. Required applications/ports per department? 4. Existing WAN links/IP addressing? 5. Existing firewall/switch/WLAN platforms? 6. Existing identity/endpoint/NAC systems? 7. Availability/performance/recovery targets? 8. Privacy and retention regulation (e.g., applicable Ugandan data-protection requirements – to be confirmed by UCU)?

## 6. Change Log
| Date | Change | Reason | Files affected |
|---|---|---|---|
| 2026-12-17 | Initial draft of Phase 02 design files | Start of design phase | 01–11 |

## 7. Requirements Traceability Update (proposed for Doc 07)
| Req | Design artefact(s) | Status |
|---|---|---|
| FR-01 | 02, 05 | Design drafted |
| FR-02 | 04 | Design drafted |
| FR-03 | 03, 06 | Design drafted |
| FR-04/08/15 | 06 | Design drafted |
| FR-05 | 02, 07 | Design drafted |
| FR-06/07 | 05, 07 | Design drafted |
| FR-09–11 | 09 | Design drafted |
| FR-12 | 08 | Design drafted |
| FR-13/14 | 09 | Design drafted |
| NFR-01–10 | 01, 05, 07, 09 | Design drafted – verification in Phase 04 |
*"Design drafted" is not "verified"; verification status stays **Planned** until evidence is captured (Doc 07 §4).*
