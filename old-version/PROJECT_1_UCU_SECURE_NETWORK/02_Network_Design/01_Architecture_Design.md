# 01 – Architecture Design

**Project:** UCU Secure Multi-Campus Network  |  **Phase:** 02_Network_Design  |  **Status:** Proposed (draft v0.1)
**Satisfies:** FR-01, FR-02, FR-03, FR-05, FR-06, NFR-03, NFR-04, NFR-06  |  **Exam ref:** Q1(b)

> Everything marked **[A-xx]** is a design assumption (see `11_Design_Decisions_and_Assumptions.md`). Nothing here is a verified fact about UCU's live network.

## 1. Design Goal
Replace the reported flat network with a layered, segmented, centrally manageable architecture where **every inter-zone flow crosses a policy-enforcement point**, inter-campus traffic is encrypted, and all security-relevant events are collected centrally.

## 2. Design Principles
| # | Principle | How it appears in the design |
|---|---|---|
| P1 | Least privilege / default deny | Inter-zone policy is deny-by-default; explicit permits only (file 06) [A-06] |
| P2 | Defense in depth | Edge firewall + internal zone firewall + NAC + IDS/IPS + HIDS + logging |
| P3 | Segmentation & controlled trust boundaries | 13 VLANs mapped to 10 security zones (file 04, 06) |
| P4 | Encrypt across untrusted transport | IPsec between all campuses [A-03] (file 05, 07) |
| P5 | Strong authentication for privileged/remote access | 802.1X, MFA, jump host in MGMT zone |
| P6 | Central visibility | Syslog/agents from all campuses to SIEM [A-07] (file 09) |
| P7 | Consistent, repeatable campus template | Same VLAN IDs, different subnet per campus [A-02] |
| P8 | No single point of failure on critical paths | Redundant core, HA firewalls, dual WAN paths (file 05) |

## 3. Campus Roles [A-09]
| Campus | Role | Reason |
|---|---|---|
| **Kampala** | Hub / central services site: primary AD & RADIUS, SIEM, ERP/finance, portal/LMS, DNS, dual ISP | Assumed largest campus; **must be validated** with ICT (open question in Doc 02/06) |
| **Mbale** | Spoke campus with local services (replica DC/RADIUS, log collector, local departmental servers) | Survives temporary WAN loss for authentication |
| **Gulu** | Spoke campus (same template as Mbale) | Consistency and easier operations |

All three are also directly connected to each other (full-mesh tunnels), so a single failed tunnel does not isolate a campus.

## 4. Layered Architecture
```
 ┌───────────────────────────────────────────────────────────────┐
 │ WAN / Internet edge  : edge routers, ISP links, IPsec endpoints│
 ├───────────────────────────────────────────────────────────────┤
 │ Security layer       : edge NGFW pair (HA) + IPS, zone policy  │
 ├───────────────────────────────────────────────────────────────┤
 │ Core / Distribution  : 2 × L3 switches (redundant, LACP)       │
 ├───────────────────────────────────────────────────────────────┤
 │ Access layer         : access switches (802.1X), WLC + APs     │
 ├───────────────────────────────────────────────────────────────┤
 │ Service layer        : SERVERS, DMZ, NAC/RADIUS, SIEM, MGMT    │
 └───────────────────────────────────────────────────────────────┘
```

| Layer | Function | Key controls |
|---|---|---|
| Access | Connects users/devices; assigns VLAN | 802.1X/MAB, port security, DHCP snooping, DAI, BPDU guard, storm control, unused ports shut in VLAN 99 |
| Core/Distribution | Aggregates VLANs, redundancy | Redundant L2 trunks (LACP), no user-to-user routing outside firewall |
| Security | Enforces inter-zone policy and internet policy | Stateful NGFW, IPS inline at edge and server ingress, logging of denies |
| WAN edge | Inter-campus and internet connectivity | IPsec (IKEv2), OSPF over tunnels, dual-path failover |
| Service | Hosts shared infrastructure | Hardened servers, HIDS agents, backups |

## 5. Security Zones (summary)
| Zone | VLAN(s) | Trust level | Purpose |
|---|---|---|---|
| MGMT | 10 | Highest (restricted) | Network device management, jump host |
| SECOPS | 15 | High | SIEM, IDS/IPS console, NAC/RADIUS admin, log collectors |
| ADMIN | 20 | High | Administrative offices, finance/HR users |
| STAFF | 30 | Medium-high | Academic staff |
| SERVERS | 70 | High (protected asset) | Internal/departmental/institutional servers |
| RESEARCH | 60 | Medium-high | Research centre users and systems |
| STUDENT | 40, 50, 110 | Low-medium | Computer labs, student wireless/wired, accommodation |
| DMZ | 80 | Low (exposed) | Public-facing services (web portal, reverse proxy) |
| GUEST | 100 | Untrusted | Public Wi-Fi, Internet only |
| NAC holding | 90, 91 | Untrusted | Quarantine and onboarding/registration |

Full definitions and flow rules: files 04 and 06.

## 6. How the Design Answers the Reported Incidents
| Reported incident / finding (Doc 05) | Architectural response |
|---|---|
| F-01 Flat network | VLAN/zone segmentation, firewall-gateway per zone |
| F-02 Unauthorized access to departmental servers | SERVERS zone behind firewall, allow-list per service, HIDS, deny logging |
| F-03 Malware infections | NAC posture + quarantine VLAN, east-west filtering, IPS, endpoint agents |
| F-04 Suspicious traffic | IDS/IPS sensors, SIEM correlation, flow/log visibility |
| F-05 Interception between campuses | IPsec tunnels (AES-GCM, certificate/PSK auth), no plaintext inter-campus traffic |

## 7. Scalability, Availability, Manageability
- **Scalability (NFR-04):** /16 per campus with summarisable /24 and /23 blocks; unused blocks reserved; new campus = new /16 + template. OSPF areas per campus keep routing tables small.
- **Availability (NFR-03/07):** redundant core and firewalls; Kampala dual ISP; Mbale/Gulu primary link + backup link [A-10]; tunnel mesh gives alternate path via the third campus.
- **Manageability (NFR-06/08):** out-of-band-style MGMT VLAN, AAA (TACACS+/RADIUS) for device login, config backups, NTP, central syslog.
- **Performance (NFR-05):** targets are *not* supplied by the case; sizing is to be validated (file 10). Firewall-as-gateway is the main throughput risk – see Decision D-04.

## 8. Simulation Mapping (Cisco Packet Tracer – supports A-08)
Packet Tracer will represent: VLANs/trunks, inter-VLAN routing, ACL-based zone policy, OSPF, GRE-over-IPsec between three edge routers, DHCP, a RADIUS/AAA server, syslog server, and guest isolation. Not representable (documented as limitations): real NGFW app inspection, Suricata/Wazuh/SIEM, full NAC posture checks. These will be shown as documented designs or sample logs in Phase 04.

## 9. Related Files
`02/03` diagrams · `04` addressing · `05` routing/WAN · `06` zone policy · `07` firewall/VPN · `08` NAC · `09` IDS/IPS/SIEM · `10` BOM · `11` decisions
