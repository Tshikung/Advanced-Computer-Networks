# 06 – Security Zones and Access Policy

**Status:** Proposed (draft v0.1)  |  **Satisfies:** FR-03, FR-04, FR-08, FR-15  |  **Exam ref:** Q1(b), Q1(c)
**Important:** application ports below are *typical defaults used as assumptions*. Doc 03 states that exact ports/dependencies must be validated with UCU.

## 1. Policy Model
1. Default action between all zones = **DENY + LOG** [A-06].
2. Permits are stateful (return traffic allowed automatically), specific by source, destination, protocol/port.
3. User → server access is only to named server groups, not to the whole SERVERS subnet.
4. No zone may initiate connections to **MGMT** except SECOPS and approved admin paths (jump host).
5. GUEST can reach only DNS/DHCP and the Internet; never any RFC 1918 range.
6. Rule review: every rule has an owner, purpose, and review date.

## 2. Zone Definitions
| Zone | VLANs | Members | Examples of assets |
|---|---|---|---|
| MGMT | 10 | Device management interfaces, jump host, NTP/config backup | Switch/AP/firewall mgmt IPs |
| SECOPS | 15 | Security tooling | SIEM, IDS console, RADIUS admin |
| ADMIN | 20 | Administrative office users | Finance, HR, registry workstations |
| STAFF | 30 | Academic staff | Staff laptops/desktops |
| STUDENT | 40, 50, 110 | Labs, student devices, accommodation | Lab PCs, BYOD |
| RESEARCH | 60 | Research centres | Research workstations, instruments |
| SERVERS | 70 | Institutional & departmental servers | AD/DNS, ERP, LMS DB, file servers |
| DMZ | 80 | Public-facing hosts | Web portal reverse proxy |
| GUEST | 100 | Public Wi-Fi | Visitor devices |
| NAC (QUAR/ONBOARD) | 90, 91 | Untrusted/limited devices | Remediation/registration only |
| REMOTE-VPN | pool 10.250.0.0/24 | Authorized remote users | Staff, researchers, admins |
| INTER-CAMPUS | tunnels | Other campuses | Same zones at remote sites |
| INTERNET | – | External | – |

## 3. Zone-to-Zone Matrix
`P` = permit specific services (see rule IDs) · `D` = deny · `L` = limited/conditional · `I` = Internet only

| From ↓ / To → | MGMT | SECOPS | ADMIN | STAFF | STUDENT | RESEARCH | SERVERS | DMZ | INTERNET | Other campus |
|---|---|---|---|---|---|---|---|---|---|---|
| **MGMT** | – | P (logs/NTP) | D | D | D | D | L (admin via jump) | L | D | L (mgmt to remote MGMT) |
| **SECOPS** | P (SNMP/SSH to devices) | – | D | D | D | D | P (agent/log mgmt) | P | P (updates) | P (collectors) |
| **ADMIN** | D | D | – | D | D | D | P (ERP, AD, file, DNS) | P (web) | P (filtered) | L (ERP/central services) |
| **STAFF** | D | D | D | – | D | D | P (AD, LMS, mail, file) | P | P (filtered) | L |
| **STUDENT** | D | D | D | D | D (client isolation) | D | L (LMS, DNS only) | P | P (filtered) | L (LMS only) |
| **RESEARCH** | D | D | D | D | D | – | L (approved research servers) | P | P | L (research collab, approved) |
| **SERVERS** | D | P (syslog/agent) | D | D | D | D | P (server-server, defined) | D | L (updates/proxy) | L (replication) |
| **DMZ** | D | P (logs) | D | D | D | D | L (app→DB only) | – | P (inbound/out as required) | D |
| **GUEST** | D | D | D | D | D | D | D | D | **I** | D |
| **QUAR/ONBOARD** | D | D | D | D | D | D | L (remediation/portal only) | D | L (patch repo, optional) | D |
| **REMOTE-VPN** | L (admin only via jump) | D | L | L (role) | D | L (role) | L (role) | P | P/L | L |
| **INTERNET** | D | D | D | D | D | D | D | L (published services only) | – | D |

## 4. Rule Base (campus firewall, ordered)
Rule format: `ID | Source | Destination | Service | Action | Log | Purpose`

### 4.1 Management and security tooling
| ID | Source | Destination | Service | Action | Log | Purpose |
|---|---|---|---|---|---|---|
| FW-001 | Jump host 10.\<c\>.10.10 | MGMT devices | SSH 22, HTTPS 443 | Permit | Y | Admin access via approved path |
| FW-002 | SECOPS | MGMT devices | SNMPv3 161, SSH 22 | Permit | Y | Monitoring, config |
| FW-003 | MGMT devices | SIEM | Syslog (TCP/TLS 6514, UDP 514 lab) | Permit | N | Logging |
| FW-004 | MGMT devices | NTP server | UDP 123 | Permit | N | Time sync |
| FW-005 | MGMT devices | RADIUS/TACACS+ | UDP 1812/1813, TCP 49 | Permit | Y | Device AAA |
| FW-006 | Any user zone | MGMT | Any | **Deny** | Y | Protect control plane |

### 4.2 Core services (all internal user zones)
| ID | Source | Destination | Service | Action | Log | Purpose |
|---|---|---|---|---|---|---|
| FW-010 | ADMIN, STAFF, STUDENT, RESEARCH | DNS servers | UDP/TCP 53 | Permit | N | Name resolution |
| FW-011 | User zones | Local DHCP relay/server | UDP 67/68 | Permit | N | DHCP |
| FW-012 | User zones | NTP | UDP 123 | Permit | N | Time |
| FW-013 | ADMIN, STAFF, RESEARCH | AD controllers | LDAP/LDAPS 389/636, Kerberos 88, SMB 445 (SYSVOL), RPC | Permit | N | Domain login, GPO |

### 4.3 User → server access
| ID | Source | Destination | Service | Action | Log | Purpose |
|---|---|---|---|---|---|---|
| FW-020 | ADMIN | Finance/ERP server group | HTTPS 443 (app) | Permit | Y | Administrative systems |
| FW-021 | ADMIN | File server group | SMB 445 | Permit | N | Shared files |
| FW-022 | STAFF | LMS / mail / dept file servers | HTTPS 443, SMB 445 (dept) | Permit | N | Teaching and work |
| FW-023 | STUDENT (40,50,110) | LMS / portal | HTTPS 443 | Permit | N | Learning resources |
| FW-024 | STUDENT | ERP/Finance/ADMIN servers | Any | **Deny** | Y | Case scenario: students → finance |
| FW-025 | RESEARCH | Approved research server group | Per-project (SSH 22, HTTPS 443, DB) | Permit | Y | Research systems |
| FW-026 | RESEARCH | ADMIN zone & finance servers | Any | **Deny** | Y | Prevent lateral movement |
| FW-027 | STAFF | ADMIN zone, finance servers | Any | **Deny** | Y | Duty separation |
| FW-028 | Lab VLAN | Lab software/licence servers | Per application | Permit | N | Practicals |

### 4.4 Internet and DMZ
| ID | Source | Destination | Service | Action | Log | Purpose |
|---|---|---|---|---|---|---|
| FW-030 | ADMIN, STAFF, RESEARCH | Internet | HTTP/HTTPS 80/443 via proxy/URL filter | Permit | Y (summary) | Controlled browsing |
| FW-031 | STUDENT | Internet | 80/443, DNS | Permit (filtered) | Y (summary) | Student internet |
| FW-032 | GUEST | DNS, DHCP | UDP 53, 67 | Permit | N | Guest basics |
| FW-033 | GUEST | Internet | HTTP/HTTPS + DNS (rate-limited) | Permit | Y (summary) | Internet only |
| FW-034 | GUEST | Any RFC1918 (10/8, 172.16/12, 192.168/16) | Any | **Deny** | Y | Guest isolation |
| FW-035 | Internet | DMZ web proxy | HTTPS 443 | Permit (IPS inline) | Y | Public portal |
| FW-036 | DMZ proxy | App/DB servers | Specific app port only | Permit | Y | Published application |
| FW-037 | DMZ | Any other internal zone | Any | **Deny** | Y | Contain DMZ compromise |
| FW-038 | Internet | Any internal | Any | **Deny** | Y | Default inbound |

### 4.5 NAC holding zones
| ID | Source | Destination | Service | Action | Log | Purpose |
|---|---|---|---|---|---|---|
| FW-040 | QUARANTINE | Remediation server | HTTPS 443, update ports | Permit | Y | Fix device |
| FW-041 | ONBOARD | Registration portal, DNS, DHCP | HTTPS 443, 53, 67 | Permit | Y | Self-registration |
| FW-042 | QUARANTINE, ONBOARD | Any other internal/Internet | Any | **Deny** | Y | Containment |

### 4.6 Inter-campus
| ID | Source | Destination | Service | Action | Log | Purpose |
|---|---|---|---|---|---|---|
| FW-050 | Branch SECOPS collectors | Kampala SIEM | Syslog TLS 6514 | Permit | N | Central logs |
| FW-051 | Branch DC / RADIUS replicas | Kampala DC / RADIUS | AD replication ports, RADIUS | Permit | Y | Directory/NAC sync |
| FW-052 | Branch ADMIN, STAFF | Kampala ERP/LMS/mail | HTTPS 443 | Permit | Y | Central services |
| FW-053 | Branch STUDENT | Kampala LMS | HTTPS 443 | Permit | N | Learning |
| FW-054 | Branch MGMT/jump | Other campus MGMT | SSH 22, HTTPS 443 | Permit | Y | Central admin |
| FW-055 | Any other inter-campus | Any | Any | **Deny** | Y | Default |

### 4.7 Remote access (see file 07)
| ID | Source | Destination | Service | Action | Log |
|---|---|---|---|---|---|
| FW-060 | VPN-Staff | Mail, LMS, file | 443, 445 | Permit | Y |
| FW-061 | VPN-Research | Approved research servers | Per project | Permit | Y |
| FW-062 | VPN-Admin | Jump host only | SSH 22 / RDP 3389 with MFA | Permit | Y |
| FW-063 | VPN pool | Any other | Any | **Deny** | Y |

### 4.8 Cleanup
| ID | Source | Destination | Service | Action | Log |
|---|---|---|---|---|---|
| FW-999 | Any | Any | Any | **Deny** | Y |

## 5. Intra-Zone and Layer-2 Policy
- STUDENT/ACCOM/GUEST wireless: **client isolation** (peer-to-peer blocked) – limits malware spread.
- Private VLAN or ACL between lab PCs where practical (D-07).
- LAB, STAFF, ADMIN: allowed intra-VLAN; endpoint protection required.

## 6. Packet Tracer Translation (stateless ACL sample)
In the lab, inter-VLAN policy is represented with extended ACLs on the L3 switch/router (cannot do true stateful rules; `established` keyword used for TCP return). Example for GUEST (applied inbound on VLAN 100 SVI):
```
ip access-list extended GUEST-IN
 permit udp any any eq 67
 permit udp any host 10.10.70.10 eq 53
 deny   ip any 10.0.0.0 0.255.255.255
 deny   ip any 172.16.0.0 0.15.255.255
 deny   ip any 192.168.0.0 0.0.255.255
 permit ip any any
```
Example STUDENT → ADMIN/SERVER restriction:
```
ip access-list extended STUDENT-IN
 permit udp any host 10.10.70.10 eq 53
 permit tcp 10.10.50.0 0.0.1.255 host 10.10.70.40 eq 443
 deny   ip any 10.10.20.0 0.0.0.255
 deny   ip any 10.10.70.0 0.0.0.255
 deny   ip any 10.10.10.0 0.0.0.255
 permit ip any any
```
*(10.10.70.40 = LMS server – placeholder.)*

## 7. Test Cases Derived From This Policy (for Phase 04)
| Test | Expected | Evidence ID |
|---|---|---|
| Guest → internal server ping/HTTPS | Blocked | EV-04 |
| Guest → Internet | Allowed | EV-04 |
| Student → finance server | Blocked | EV-03 |
| Student → LMS 443 | Allowed | EV-03 |
| Staff → admin VLAN | Blocked | EV-03 |
| Admin → ERP 443 | Allowed | EV-03 |
| KLA → MBL allowed service via tunnel | Allowed | EV-05 |
| Non-approved inter-campus service | Blocked | EV-03 |
| User VLAN → MGMT | Blocked | EV-03 |
