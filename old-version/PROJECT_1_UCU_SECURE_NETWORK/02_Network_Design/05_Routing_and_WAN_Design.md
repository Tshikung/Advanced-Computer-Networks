# 05 – Routing and WAN Design

**Status:** Proposed (draft v0.1)  |  **Satisfies:** FR-01, FR-06, NFR-01, NFR-02, NFR-03, NFR-07  |  **Exam ref:** Q1(b), Q1(c)

## 1. WAN Topology
- Three campuses connected by a **full mesh of IPsec-protected tunnels** over the available Internet/ISP underlay [A-03]. The case does not specify existing providers, bandwidth or SLAs; the underlay is therefore generic.
- **Kampala**: two edge routers, two ISPs (ISP-A, ISP-B) [A-10].
- **Mbale / Gulu**: one edge router each, a primary link and a backup link (second ISP or cellular) [A-10].
- Tunnel mesh: KLA–MBL, KLA–GUL, MBL–GUL (+ KLA R2 backup tunnels). If KLA–GUL fails, Gulu reaches Kampala through Mbale.

## 2. Encapsulation Choice
| Option | Pros | Cons | Decision |
|---|---|---|---|
| Crypto-map policy-based IPsec | Simple | Cannot carry routing protocols, scales poorly | Not used in production |
| **GRE over IPsec (or IPsec VTI)** | Carries OSPF multicast, simple routing, failover | Small overhead (MTU) | **Selected** |
| DMVPN | Scales to many sites | Complexity not warranted for 3 sites | Future option |

Reasons: dynamic routing over the tunnel gives automatic failover; GRE-over-IPsec is supported in Packet Tracer, which supports the A-08 simulation plan (D-02). Tunnel MTU 1400, `ip tcp adjust-mss 1360`.

## 3. Routing Design
**Protocol: OSPFv2, multi-area, authenticated (SHA/MD5 per platform).**

| Area | Content | Router role |
|---|---|---|
| Area 0 | Tunnel mesh (172.16.0.0/16 range) + loopbacks | Backbone |
| Area 1 | Kampala campus 10.10.0.0/16 | Kampala edge = ABR |
| Area 2 | Mbale campus 10.20.0.0/16 | Mbale edge = ABR |
| Area 3 | Gulu campus 10.30.0.0/16 | Gulu edge = ABR |

- Each ABR advertises **one summary** per campus (10.10.0.0/16 etc.) into Area 0 [A-01].
- Campus-internal routing is minimal: firewall holds connected zone subnets and a route to the edge router; edge router redistributes/advertises campus summary.
- Passive-interface on all non-transit links; OSPF authentication on tunnel interfaces.
- Internet default route: static default (floating, AD 1 primary / AD 10 secondary) with IP SLA tracking at Kampala; Mbale/Gulu default to local ISP **or** (policy choice) hairpin via Kampala for central inspection – see D-05.
- **BGP is not used** – single AS, no multihoming to external ASNs is stated by the case.

### Route preference (cost)
| Path | OSPF cost |
|---|---|
| Direct tunnel | 10 |
| Via third campus | 20 |
| Backup tunnel via KLA-R2 | 15 |

## 4. Internet Breakout Policy (D-05)
| Option | Benefit | Cost |
|---|---|---|
| A. Local breakout at each campus | Lower latency; saves inter-campus bandwidth | Needs full NGFW/IPS at every site |
| **B. Central breakout via Kampala (default for ADMIN, SERVERS, STAFF, RESEARCH)** | Single inspection/logging point | Dependent on WAN bandwidth |
| C. Local breakout for GUEST and STUDENT | Keeps bulk traffic off tunnels | Needs web filtering locally |

**Proposed:** hybrid – GUEST/STUDENT/ACCOM use local breakout; ADMIN/STAFF/RESEARCH use central breakout. To be confirmed after bandwidth is known (placeholder, unmeasured).

## 5. Failover Behaviour
| Failure | Expected behaviour | Detect by |
|---|---|---|
| KLA–GUL tunnel down | OSPF reconverges via Mbale | Dead interval / BFD (if supported) |
| KLA-R1 down | Traffic uses KLA-R2 backup tunnels | OSPF, HSRP/tracking |
| ISP-A down (Kampala) | Default route to ISP-B; tunnels re-established from R2 | IP SLA track |
| Branch primary link down | Backup link up; tunnel re-established | IP SLA / keepalive |
| Core switch 1 down | Core 2 carries traffic (LACP/redundant trunks, spanning tree rapid) | STP/LACP |
| Firewall A down | Firewall B active (stateful HA) | HA heartbeat |

Failover **times are not stated as targets** – to be measured in simulation and reported (NFR-03).

## 6. Quality of Service (NFR-05)
Classes (proposed): Network control (OSPF/IKE) · Voice/real-time (if used) · Critical business apps (ERP/LMS) · Best effort · Scavenger (guest/bulk). Applied on edge-router WAN interfaces; actual bandwidth percentages require capacity data.

## 7. IPsec Summary (full parameters in file 07)
IKEv2 · AES-256 (GCM where supported) · SHA-256 · DH group 14+ (19/20 preferred) · PFS · certificate or strong PSK auth · lifetimes defined in file 07.

## 8. Packet Tracer Implementation Notes
- Routers: 3 edge routers (ISR 4331/2911 class) with security license enabled; ISP cloud = 1–2 routers in the middle with placeholder public addresses.
- GRE tunnels + crypto map applied to the physical interface; OSPF over tunnel.
- Lab-specific parameters differ from production (DH group 2/5, SHA-1/AES-256, PSK) – recorded as a limitation in Phase 04.
