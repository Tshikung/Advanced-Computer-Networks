# 07 – Firewall and VPN Design

**Status:** Proposed (draft v0.1)  |  **Satisfies:** FR-04, FR-05, FR-06, FR-07, FR-08, NFR-01, NFR-02  |  **Exam ref:** Q1(b), Q1(c)

## 1. Firewall Architecture
### 1.1 Placement
| Layer | Device | Purpose |
|---|---|---|
| **Perimeter / edge** | NGFW pair (HA) behind edge routers at each campus | Internet policy, NAT, VPN termination, IPS at the boundary |
| **Internal zone enforcement** | Same HA firewall pair using zone interfaces/sub-interfaces (802.1Q) | Inter-zone policy between all VLANs |
| **Host firewalls** | OS firewalls on servers; endpoint firewalls on managed devices | Last line of defence (defense in depth) |
| **Wireless** | WLC policy: client isolation, guest ACL | Layer-2/wireless-specific control |

Single HA pair at each campus acts as both edge and zone firewall (D-04). **Trade-off:** simplest rule management and full inspection of east-west traffic vs throughput risk; if sizing shows the limit is exceeded, split into edge firewall + internal firewall (`10_Equipment_and_Logical_BOM.xlsx`, sizing notes).

### 1.2 Firewall Interfaces (per campus)
`outside` (to edge router) · `ZONE-MGMT` · `ZONE-SECOPS` · `ZONE-ADMIN` · `ZONE-STAFF` · `ZONE-STUDENT` (VLANs 40/50/110) · `ZONE-RESEARCH` · `ZONE-SERVERS` · `ZONE-DMZ` · `ZONE-GUEST` · `ZONE-NAC` · `ha-sync`.
Connected to core switches by redundant LACP trunks.

### 1.3 Features Enabled
Stateful inspection · zone-based policy · NAT (outbound PAT, inbound static for DMZ) · application identification/URL filtering (where licensed) · IPS profile per zone pair · anti-malware on web/mail where supported · geo/IP reputation blocks · logging to SIEM · anti-spoofing (uRPF/ingress filtering) · management only from MGMT.

### 1.4 Firewall Hardening
Disable unused services · management only via HTTPS/SSH from jump host · AAA with MFA for admins · config backup after every change · change control with peer review · rule expiry review · time sync.

## 2. Access Control and Least Privilege (summary)
- Rule base: file 06 §4.
- Role-to-resource model: users get access by **role group** (e.g., `GRP-ADMIN-FIN`, `GRP-RESEARCH-PROJ-X`); firewall objects map to server groups.
- Admin accounts separate from daily accounts; privileged access only through jump host with MFA and session logging.
- Quarterly rule and access review (design practice, not a measured claim).

## 3. Site-to-Site VPN (IPsec)
### 3.1 Design
- Full mesh among edge routers: KLA–MBL, KLA–GUL, MBL–GUL, + KLA-R2 backup (file 05).
- GRE over IPsec (transport mode) or IPsec VTI (tunnel mode); OSPF runs inside.
- Interesting traffic: GRE between the loopback/WAN endpoints (all campus traffic inside the tunnel).

### 3.2 IPsec Security Associations
| Item | Production design (proposed) | Packet Tracer lab (feasible) |
|---|---|---|
| Protocol | IKEv2 / ESP | IKEv1 (ISAKMP) / ESP |
| **IKE (Phase 1) SA** | AES-256, SHA-256, DH group 19/20 (min 14) | AES-256, SHA, DH group 2 or 5 |
| Authentication | X.509 certificates from internal CA (preferred); long random PSK acceptable interim | Pre-shared key |
| IKE SA lifetime | 24 h (86 400 s) | 86 400 s |
| **IPsec (Phase 2 / Child) SA** | ESP AES-256-GCM (or AES-256 + SHA-256-HMAC) | ESP AES-256 + SHA-HMAC |
| Child SA lifetime | 1 h (3 600 s) and/or data volume | 3 600 s |
| PFS | Enabled (same DH group) | Optional |
| Mode | Tunnel (VTI) / Transport (GRE-over-IPsec) | Transport for GRE |
| Dead peer detection | 10–30 s keepalive | `crypto isakmp keepalive` |
| Anti-replay | Enabled (window 64+) | default |

### 3.3 What These Provide
| Property | Mechanism |
|---|---|
| Confidentiality | ESP encryption (AES) |
| Integrity | HMAC or AEAD tag |
| Authentication | Certificates/PSK in IKE |
| Replay protection | ESP sequence numbers |
| Tamper/intercept resistance (F-05) | Eavesdropper sees only ciphertext on WAN |

### 3.4 Establishment Flow (explain in report)
1. Interesting traffic (GRE/route) triggers or tunnel is always-on.
2. IKE phase 1 – peers negotiate algorithms, run DH, authenticate (IKE SA).
3. IKE phase 2/Child SA – negotiate ESP transform, selectors, keys (IPsec SA pair, one per direction).
4. Data flows encrypted; SAs rekeyed before lifetime expiry; DPD detects peer loss and triggers re-establishment.

### 3.5 Lab Configuration Skeleton (Kampala R1 ↔ Mbale R1) – illustrative
```
crypto isakmp policy 10
 encryption aes 256
 hash sha
 authentication pre-share
 group 5
 lifetime 86400
crypto isakmp key <LAB-PSK> address 203.0.113.6
crypto ipsec transform-set TS-UCU esp-aes 256 esp-sha-hmac
 mode transport
crypto map CM-UCU 10 ipsec-isakmp
 set peer 203.0.113.6
 set transform-set TS-UCU
 match address ACL-GRE-KLA-MBL
interface g0/0
 crypto map CM-UCU
interface tunnel1
 ip address 172.16.1.1 255.255.255.252
 tunnel source g0/0
 tunnel destination 203.0.113.6
```
*(Pre-shared key must never appear in the final report – use a placeholder.)*

## 4. Remote-Access VPN
### 4.1 Design
| Element | Proposal |
|---|---|
| Termination | Kampala NGFW (primary) / Mbale NGFW (secondary) — in `outside`/DMZ-side VPN interface |
| Protocol | IKEv2/IPsec or TLS (SSL) VPN client; both support MFA (candidate choice D-08) |
| Authentication | AD credentials via RADIUS **+ MFA (TOTP/push)**; certificate on managed device where possible |
| Authorization | AD group → VPN group policy → firewall rule (FW-060–063) |
| Address pool | 10.250.0.0/24 |
| Split tunnelling | **Disabled** by default (full tunnel for privileged roles); allowed only for specific, documented groups |
| Posture check | OS version, AV active, disk encryption (staff devices); failing → restricted/no access |
| Session control | Idle timeout 30 min, max session 12 h (design targets, adjustable) |
| Logging | All authentications, session start/stop, group, source IP to SIEM |
| Brute-force defence | Lockout/rate-limit, geo/IP-reputation, alert in SIEM |

### 4.2 VPN Groups and Access
| Group | Who | Reachable resources | Not allowed |
|---|---|---|---|
| VPN-STAFF | Academic/admin staff | Mail, LMS, files, ERP (admin only) | MGMT, SECOPS, other users |
| VPN-RESEARCH | Researchers | Approved research servers | ADMIN/finance |
| VPN-ADMIN-IT | Network admins | Jump host only → MGMT | Direct device access |
| VPN-VENDOR | Contractors (temporary) | Named host(s), time-limited account | Everything else; auto-expire |

### 4.3 Secure Access to Resources by Remote Users
1. User authenticates (password + MFA) → posture check → group policy applied.
2. Traffic enters the VPN zone; firewall rules (not VPN group alone) decide reachability.
3. Privileged sessions only via jump host, with session recording and individual accounts.
4. Applications published through the DMZ reverse proxy where VPN is unnecessary (e.g., LMS web).

## 5. Firewall Logging and Change Control
Log denies and permits for sensitive zones to SIEM · sync NTP · change request ID in rule comment · test in lab before production · config backups versioned.

## 6. Assumptions/Validation
Product choice, firewall throughput/licensing, certificate authority availability, MFA provider, and whether UCU already has a firewall platform (open question in Doc 06 §5, item 5).
