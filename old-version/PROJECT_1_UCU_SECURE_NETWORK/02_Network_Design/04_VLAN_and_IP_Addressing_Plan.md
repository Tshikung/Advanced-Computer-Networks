# 04 – VLAN and IP Addressing Plan

**Status:** Proposed (draft v0.1)  |  **Satisfies:** FR-02, FR-03, NFR-04  |  **Exam ref:** Q1(b)
**All subnets are design assumptions [A-01, A-02, A-11]; user/device counts are unknown and must be validated.**

## 1. Addressing Scheme
- Private space **10.0.0.0/8** (RFC 1918).
- One /16 per campus: **Kampala 10.10.0.0/16**, **Mbale 10.20.0.0/16**, **Gulu 10.30.0.0/16**. Summary routes per campus.
- Pattern: `10.<campus>.<vlan-block>.0/<mask>` – the third octet matches the VLAN ID for /24 blocks, so addresses are self-documenting.
- Reserved: 10.40.0.0/16–10.90.0.0/16 for future campuses/sites.
- Infrastructure ranges: loopbacks `10.255.0.0/24`; inter-campus tunnels `172.16.0.0/24`; remote-access VPN pool `10.250.0.0/24`.
- WAN underlay addresses use RFC 5737 documentation ranges as **placeholders** (real ISP addresses unknown).
- Gateway convention: `.1` = zone gateway (firewall interface or SVI). In HA, `.2`/`.3` = firewall A/B physical, `.1` = virtual.
- Static/infrastructure hosts use `.4–.50`; DHCP pools start at `.100` unless noted.

## 2. VLAN Table (same IDs at every campus) [A-02]
| VLAN | Name | Zone | Purpose | Subnet (Kampala `10.10`) | Mask | Usable hosts | Gateway | DHCP range |
|---|---|---|---|---|---|---|---|---|
| 10 | MGMT | MGMT | Switch/router/firewall/AP mgmt, jump host | 10.10.10.0 | /24 | 254 | 10.10.10.1 | static only |
| 15 | SECOPS | SECOPS | SIEM, IDS console, RADIUS admin, collectors | 10.10.15.0 | /24 | 254 | 10.10.15.1 | static only |
| 20 | ADMIN | ADMIN | Administrative offices, finance, HR | 10.10.20.0 | /24 | 254 | 10.10.20.1 | .100–.250 |
| 30 | STAFF | STAFF | Academic staff and departments | 10.10.30.0 | /24 | 254 | 10.10.30.1 | .100–.250 |
| 40 | LAB | STUDENT | Computer laboratories | 10.10.40.0 | /24 | 254 | 10.10.40.1 | .100–.250 |
| 50 | STUDENT | STUDENT | Student wired/wireless (campus) | 10.10.50.0 | /23 | 510 | 10.10.50.1 | 10.10.50.100–10.10.51.250 |
| 60 | RESEARCH | RESEARCH | Research centres and labs | 10.10.60.0 | /24 | 254 | 10.10.60.1 | .100–.250 |
| 70 | SERVERS | SERVERS | Institutional & departmental servers | 10.10.70.0 | /24 | 254 | 10.10.70.1 | static only |
| 80 | DMZ | DMZ | Public-facing web/proxy services | 10.10.80.0 | /24 | 254 | 10.10.80.1 | static only |
| 90 | QUARANTINE | NAC | Non-compliant/infected devices | 10.10.90.0 | /24 | 254 | 10.10.90.1 | .100–.250 |
| 91 | ONBOARD | NAC | Unregistered devices – registration portal | 10.10.91.0 | /24 | 254 | 10.10.91.1 | .100–.250 |
| 100 | GUEST | GUEST | Public Wi-Fi | 10.10.100.0 | /22 | 1022 | 10.10.100.1 | 10.10.100.100–10.10.103.250 |
| 110 | ACCOM | STUDENT | Student accommodation | 10.10.110.0 | /23 | 510 | 10.10.110.1 | 10.10.110.100–10.10.111.250 |
| 99 | BLACKHOLE | – | Native/unused ports; no SVI, no subnet | – | – | – | – | – |

*Rationale for sizes:* /23 for student/accommodation and /22 for guest because they are expected to be the largest populations; /24 for the rest. **Sizes are provisional** – the case supplies no device counts.

## 3. Per-Campus Subnets
Replace `10.10` with the campus prefix. Block offsets are identical.

| VLAN | Kampala | Mbale | Gulu |
|---|---|---|---|
| 10 MGMT | 10.10.10.0/24 | 10.20.10.0/24 | 10.30.10.0/24 |
| 15 SECOPS | 10.10.15.0/24 | 10.20.15.0/24 | 10.30.15.0/24 |
| 20 ADMIN | 10.10.20.0/24 | 10.20.20.0/24 | 10.30.20.0/24 |
| 30 STAFF | 10.10.30.0/24 | 10.20.30.0/24 | 10.30.30.0/24 |
| 40 LAB | 10.10.40.0/24 | 10.20.40.0/24 | 10.30.40.0/24 |
| 50 STUDENT | 10.10.50.0/23 | 10.20.50.0/23 | 10.30.50.0/23 |
| 60 RESEARCH | 10.10.60.0/24 | 10.20.60.0/24 | 10.30.60.0/24 |
| 70 SERVERS | 10.10.70.0/24 | 10.20.70.0/24 | 10.30.70.0/24 |
| 80 DMZ | 10.10.80.0/24 | 10.20.80.0/24 *(optional)* | 10.30.80.0/24 *(optional)* |
| 90 QUARANTINE | 10.10.90.0/24 | 10.20.90.0/24 | 10.30.90.0/24 |
| 91 ONBOARD | 10.10.91.0/24 | 10.20.91.0/24 | 10.30.91.0/24 |
| 100 GUEST | 10.10.100.0/22 | 10.20.100.0/22 | 10.30.100.0/22 |
| 110 ACCOM | 10.10.110.0/23 | 10.20.110.0/23 | 10.30.110.0/23 |
| **Campus summary** | **10.10.0.0/16** | **10.20.0.0/16** | **10.30.0.0/16** |

## 4. Infrastructure Addressing
### 4.1 Loopbacks (router IDs, VPN/management source)
| Device | Loopback0 |
|---|---|
| EDGE-KLA-R1 | 10.255.0.1/32 |
| EDGE-KLA-R2 | 10.255.0.4/32 |
| EDGE-MBL-R1 | 10.255.0.2/32 |
| EDGE-GUL-R1 | 10.255.0.3/32 |

### 4.2 Inter-campus tunnels (GRE/IPsec, point-to-point /30)
| Tunnel | Subnet | Side A | Side B |
|---|---|---|---|
| KLA–MBL | 172.16.1.0/30 | .1 EDGE-KLA-R1 | .2 EDGE-MBL-R1 |
| KLA–GUL | 172.16.2.0/30 | .1 EDGE-KLA-R1 | .2 EDGE-GUL-R1 |
| MBL–GUL | 172.16.3.0/30 | .1 EDGE-MBL-R1 | .2 EDGE-GUL-R1 |
| KLA–MBL (backup via R2) | 172.16.4.0/30 | .1 EDGE-KLA-R2 | .2 EDGE-MBL-R1 |
| KLA–GUL (backup via R2) | 172.16.5.0/30 | .1 EDGE-KLA-R2 | .2 EDGE-GUL-R1 |

### 4.3 WAN underlay (placeholders only)
| Link | Subnet (placeholder) |
|---|---|
| KLA ISP-A | 203.0.113.0/30 (CE .2) |
| KLA ISP-B | 198.51.100.0/30 (CE .2) |
| MBL primary | 203.0.113.4/30 (CE .6) |
| GUL primary | 203.0.113.8/30 (CE .10) |
| MBL / GUL backup | 192.0.2.0/30 and 192.0.2.4/30 |

### 4.4 Firewall transit and remote access
| Item | Value |
|---|---|
| Edge router ↔ edge NGFW transit (per campus) | 10.\<c\>.254.0/30 (router .1, firewall .2) |
| Firewall HA sync/heartbeat | 10.\<c\>.253.0/30 (not routed) |
| Remote-access VPN pool | 10.250.0.0/24 (Kampala firewall) |

### 4.5 Fixed host addresses (Kampala example; same last octets at other campuses)
| Service | VLAN | Address |
|---|---|---|
| Jump host | 10 | 10.10.10.10 |
| SIEM / log server | 15 | 10.10.15.10 |
| IDS management console | 15 | 10.10.15.11 |
| NAC policy server (primary RADIUS) | 15 | 10.10.15.20 |
| Active Directory / DNS (primary) | 70 | 10.10.70.10 |
| NTP / config-backup server | 10 | 10.10.10.20 |
| Finance/ERP server | 70 | 10.10.70.30 |
| Web portal reverse proxy | 80 | 10.10.80.10 |
| Remediation server (patch/AV) | 90 | 10.10.90.10 |
| Registration portal | 91 | 10.10.91.10 |
Mbale/Gulu: local RADIUS replica `.21`, DC/DNS replica `.11`, log collector `.12` (VLAN 15).

## 5. Layer-2 Security Settings per VLAN (all campuses)
- VTP **transparent/off**; trunks allow only needed VLANs; native VLAN 99; DTP disabled.
- DHCP snooping on all user VLANs; trusted ports only toward DHCP servers/firewall.
- Dynamic ARP Inspection and IP Source Guard on user VLANs (where supported).
- Port-security / 802.1X limit; BPDU guard + portfast on access ports; storm control.
- Unused ports: shutdown, VLAN 99.

## 6. Validation Items
Device counts per VLAN · whether Mbale/Gulu need a DMZ · actual ISP addressing · whether existing addressing must be preserved or migrated.
