# 09 – IDS/IPS and Monitoring Design

**Status:** Proposed (draft v0.1)  |  **Satisfies:** FR-09, FR-10, FR-11, FR-13, FR-14, NFR-06, NFR-08  |  **Exam ref:** Q1(d), Q1(f)
Product names are *candidates* (D-12); the case does not state existing tools.

## 1. Detection Strategy Overview
| Layer | Technology (candidate) | Mode | Purpose |
|---|---|---|---|
| Network IPS | Suricata/Snort or NGFW IPS | **Inline** at Internet edge and DMZ/SERVERS ingress | Block known attacks |
| Network IDS | Suricata/Snort + Zeek (optional) | **Passive** via SPAN/TAP on core uplinks, SERVERS, ADMIN, inter-campus decrypted side | Visibility and detection of lateral movement |
| Host IDS/EDR | Wazuh agent / OSSEC / EDR | Agent on servers and managed endpoints | File integrity, log analysis, rootkit/malware, process activity |
| Flow analytics | NetFlow/IPFIX collector | Passive | Anomaly baselining, exfiltration detection |
| SIEM | Wazuh+OpenSearch / ELK / Graylog | Central at Kampala | Correlation, alerting, case tracking |

New sensors start in **IDS (alert-only) mode** for tuning; move rules to IPS (drop) after false-positive review [D-13].

## 2. Sensor Placement (per campus template)
| ID | Location | Type | Sees |
|---|---|---|---|
| S1 | Between edge router and NGFW (outside) | IPS inline / NGFW IPS | Internet-facing attacks, scans |
| S2 | DMZ interface | IPS inline | Attacks on published services |
| S3 | SERVERS zone uplink (SPAN/TAP) + inline IPS on FW zone pair | IDS+IPS | Attacks on servers, east-west |
| S4 | Core switch uplinks (SPAN) | IDS | East-west malware spread, scans |
| S5 | Tunnel inner side (post-decryption, behind edge) | IDS | Inter-campus traffic content |
| S6 | GUEST/STUDENT egress | IDS (light rule set) | Abuse, bot traffic |
| H1 | Servers (AD, ERP, LMS, file, DB) | HIDS agent | Host events |
| H2 | Staff/admin/research endpoints | HIDS/EDR agent | Malware, persistence |
Encrypted traffic: IPS sees metadata only unless decryption is applied; TLS inspection limited to Internet-bound traffic where policy and privacy permit (D-14).

## 3. Roles of the Detection Technologies
### 3.1 NIDS vs HIDS
| Aspect | Network-based (NIDS/NIPS) | Host-based (HIDS) |
|---|---|---|
| Vantage point | Network segments | Individual host |
| Strengths | Broad coverage, no host load, sees scanning/propagation | Sees local activity (file/registry/process), works with encrypted traffic |
| Weaknesses | Blind to encrypted payload and host internals; placement-dependent | Needs agents and maintenance; compromised host can be tampered with |
| Examples at UCU | Port scan from student VLAN; exploit against DMZ | Unauthorized change in a departmental server's files; repeated admin-account failures |

### 3.2 Signature-based vs Anomaly-based
| Aspect | Signature-based | Anomaly-based |
|---|---|---|
| Method | Match patterns of known attacks (rule sets, hash/IOC) | Compare with baseline of normal behavior (statistical/ML/rules on thresholds) |
| Strength | Accurate for known threats, low false positives | Can reveal new/unknown behavior |
| Weakness | Misses zero-days; needs updates | More false positives; needs baseline/tuning |
| UCU use | Known exploits, malware C2 domains/IPs, brute-force signatures | Unusual volume from a lab PC, student accessing admin subnet, off-hours server logins, data exfil volume |
Use both: signatures for blocking (IPS), anomaly alerts for investigation.

### 3.3 Example Detection Scenarios (for FR-11 evidence)
| ID | Scenario | Detection | Source |
|---|---|---|---|
| DS-01 | Student VLAN scans server subnet | Signature (scan) + FW deny spike | S4, firewall |
| DS-02 | Exploit attempt on web portal | IPS signature | S2 |
| DS-03 | Malware beaconing to known C2 | Signature/IOC + DNS anomaly | S1, DNS logs |
| DS-04 | Lab PC suddenly sends large outbound volume | Anomaly (flow baseline) | NetFlow |
| DS-05 | 10+ failed admin logins then success | SIEM correlation | AD/server logs |
| DS-06 | Unauthorized change to server config/web files | HIDS FIM | H1 |
| DS-07 | Rogue DHCP/ARP spoofing | Switch snooping/DAI logs | Switch syslog |
| DS-08 | Guest attempts to reach internal ranges | Firewall deny FW-034 repeated | Firewall |
| DS-09 | IKE/IPsec negotiation failures from unknown peer | VPN logs | Edge router/FW |

## 4. IPS Response Actions
| Severity | Detected threat | Automated response | Human follow-up |
|---|---|---|---|
| Low | Policy violation, port probe | Alert + log | Review in daily triage |
| Medium | Repeated scan, brute-force | Alert; rate-limit; temporary source block (e.g., 30–60 min, tunable) | Analyst checks, adjusts |
| High | Known exploit, malware download/C2 | **Drop packet, reset connection, block source/destination**, alert SOC | Investigate host; start incident |
| Critical | Confirmed active compromise (HIDS + NIDS agree) | Above + **quarantine host via NAC CoA** (VLAN 90) or shut port | Incident response procedure (§7) |
IPS safeguards: whitelist critical hosts (DNS, AD) to avoid self-inflicted outage; fail-open policy for inline sensor on critical paths decided case by case (D-13); change control for rule updates.

## 5. Logging Architecture (FR-13, NFR-08)
```
Devices/Servers/Endpoints/NAC/VPN/IDS  ──►  Campus log collector (VLAN 15)  ──TLS syslog / agent──►  Kampala SIEM (10.10.15.10)
                                                                                                  └► Alerts, dashboards, case notes
```
Branch collector buffers during WAN loss and forwards on restore.

| Log source | Events | Method |
|---|---|---|
| Firewalls | Allow/deny, NAT, IPS, VPN, admin logins, rule changes | Syslog |
| Routers/switches/WLC | Config changes, auth, STP/DHCP snooping/DAI, port-security, interface state, OSPF/IPsec | Syslog + SNMPv3 traps |
| RADIUS/NAC | Accept/reject, posture result, VLAN assignment, CoA | Syslog/API |
| Active Directory | Logons, lockouts, privilege use, group changes | Agent/WEF |
| Servers | OS/security logs, application errors, FIM | Agent |
| Endpoints | AV/EDR alerts | Agent |
| IDS/IPS | Alerts and metadata | Syslog/EVE JSON |
| DNS/DHCP | Queries, leases | Syslog |
| VPN | Auth, session, source, group | Syslog |
| Flow | NetFlow/IPFIX | Collector |
Time: all devices on NTP from MGMT; same time zone (EAT, UTC+3) displayed, stored in UTC.
**Retention:** design proposal – hot searchable period and archive period to be set after storage sizing and legal/records requirements (Doc 06 §5 item 8). No specific numeric target is claimed here.
**Log integrity:** restricted SIEM access, write-once/forwarded copy, hashed archives.

## 6. Alerting and Classification
### 6.1 Alert Sources → Priority
| Priority | Definition | Examples | Notification | Response expectation (design target) |
|---|---|---|---|---|
| **P1 – Critical** | Active compromise or loss of critical service/data | Ransomware activity, confirmed admin account takeover, tunnel/firewall total failure | Immediate page + email | Immediate engagement |
| **P2 – High** | Likely compromise or major control failure | Malware C2 from host, exploit on server, IDS drop of exploit, mass scan inside | Email + SMS | Same working period |
| **P3 – Medium** | Suspicious or policy violation | Repeated denied access, guest scan attempts, posture failure | Ticket | Within working day |
| **P4 – Low/Info** | Informational | Single failed login, blocked known-bad inbound | Dashboard | Periodic review |
*(Timings are proposed design targets, not UCU requirements.)*

### 6.2 Correlation Rules (starter set)
Brute-force then success · host contacting many internal IPs/ports · quarantine event followed by re-appearing infection · admin login from new location/outside hours · configuration change outside change window · new device on MGMT · VPN login from impossible locations · IDS alert + HIDS alert on same host within a window.

## 7. Incident Response Framework (summary – expanded in Phase 05)
| Stage | Activities | Network-specific actions |
|---|---|---|
| **1. Preparation** | Roles, contact list, playbooks, backups tested, tools | Gold config backups, rule-sets, clean images |
| **2. Detection & Triage** | SIEM/IDS alert → verify → classify P1–P4 | Check logs, confirm scope |
| **3. Containment** | Short-term and long-term isolation | NAC CoA to VLAN 90; shut port; block IPs at FW; disable account/VPN user; isolate zone or tunnel in severe case |
| **4. Eradication / Investigation** | Root cause, evidence, remove malware, patch | Pull logs/pcap, check lateral movement paths, reset credentials |
| **5. Recovery / Restoration** | Rebuild/restore from known-good, staged return | Restore configs; re-enable zones gradually; monitor closely |
| **6. Post-incident review** | Lessons learned, rule tuning, report | Update ACLs/IPS signatures, training |
Evidence handling: preserve logs/images, maintain timestamps and chain of custody. Backups of server data and device configs: schedule and recovery objectives (RTO/RPO) **to be agreed with management – not assumed**.

## 8. Packet Tracer / Lab Evidence Plan
| Evidence | How |
|---|---|
| EV-06 IDS alert example | PT has limited IDS; use a Suricata VM/sample alert or documented capture; label as illustration |
| EV-07 Log example | PT syslog server showing device events (interface flap, ACL deny `log`, config change) |
| EV-04 Guest isolation | Ping/web tests with ACL hit counters |
