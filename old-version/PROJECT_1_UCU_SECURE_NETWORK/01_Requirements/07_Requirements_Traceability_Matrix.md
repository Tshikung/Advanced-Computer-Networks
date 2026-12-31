# Requirements Traceability Matrix

**Project:** UCU Secure Multi-Campus Network  
**Version:** 1.0

## 1. Purpose
The traceability matrix links examination requirements to proposed design elements and verification evidence. It helps demonstrate that the project has addressed the case requirements and that each important design decision can be tested.

## 2. Traceability Matrix

| Requirement ID | Requirement summary | Design artefact / component | Planned verification evidence | Status |
|---|---|---|---|---|
| FR-01 | Connect Kampala, Mbale and Gulu | Multi-campus topology; WAN routing | Inter-campus reachability tests | Planned |
| FR-02 | Segment the network | VLAN and subnet plan | VLAN membership and trunk output | Planned |
| FR-03 | Define required security zones | Zone diagram and zone matrix | Architecture review | Planned |
| FR-04 | Control inter-zone communication | ACL/firewall rule matrix | Allowed and denied traffic tests | Planned |
| FR-05 | Place firewalls appropriately | Edge and zone-boundary design | Topology and policy review | Planned |
| FR-06 | Secure site-to-site communication | IPsec VPN design | Tunnel status and protected traffic test, if simulator supports it | Planned |
| FR-07 | Define remote-access VPN | Remote-access policy | Authentication and access-policy review | Planned |
| FR-08 | Apply least privilege | Role-to-resource access matrix | Negative and positive access tests | Planned |
| FR-09 | Provide network IDS/IPS strategy | IDS/IPS architecture and rules | Alert/prevention scenario evidence | Planned |
| FR-10 | Include host-based detection | Endpoint/server monitoring plan | Configuration or documented design evidence | Planned |
| FR-11 | Explain signature and anomaly detection | Detection strategy | Example detection scenarios | Planned |
| FR-12 | Define NAC for device categories | NAC decision matrix | Device onboarding/quarantine walkthrough | Planned |
| FR-13 | Centralize security logs | Logging and monitoring architecture | Sample forwarded logs or documented flow | Planned |
| FR-14 | Define incident response and recovery | Incident-response workflow | Tabletop scenario and recovery checklist | Planned |
| FR-15 | Permit legitimate and block unauthorized traffic | End-to-end security policy | Access-control test matrix | Planned |
| NFR-01–03 | Confidentiality, integrity and availability | Encryption, authentication and resilience design | Configuration review and failover/security tests | Planned |
| NFR-04–10 | Scalability, performance, manageability, reliability, auditability, interoperability and usability | Addressing, capacity, monitoring and operations design | Design review and selected measurements | Planned |

## 3. Examination Coverage Checklist

| Examination area | Planned project output |
|---|---|
| Question 1(a): security assessment | Existing System Assessment and risk analysis |
| Question 1(b): secure architecture | Topology, VLANs, security zones, firewalls, NAC and inter-campus connectivity |
| Question 1(c): firewall and VPN policy | Rule matrix, site-to-site and remote-access VPN design, IPsec explanation |
| Question 1(d): IDS/IPS | Network-based and host-based detection; signature/anomaly detection; response actions |
| Question 1(e): segmentation and NAC | Device-category policy and onboarding/quarantine plan |
| Question 1(f): monitoring and response | Logs, alerting, classification, containment, investigation and restoration |

## 4. Evidence Register
As implementation proceeds, record evidence using stable filenames. Suggested examples:
- `EV-01_topology_v1.png`
- `EV-02_vlan_configuration.png`
- `EV-03_inter_vlan_acl_test.png`
- `EV-04_guest_isolation_test.png`
- `EV-05_ipsec_tunnel_status.png`
- `EV-06_ids_alert_example.png`
- `EV-07_monitoring_log_example.png`

Only mark an item complete after the corresponding evidence has actually been captured and reviewed.

## 5. Change Control
When a requirement, assumption or design decision changes:
1. Record the change and reason.
2. Identify affected design and implementation artefacts.
3. Update the relevant requirement or test.
4. Re-run affected tests.
5. Preserve earlier evidence where it is useful for comparison.
