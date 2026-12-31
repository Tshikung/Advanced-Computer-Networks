# Design Worksheet – decisions YOU must make and justify (parts a, b, e, f)

For each item: choose, state why, state the trade-off. Send me your draft and I'll review it.

## (a) Hybrid cloud
- Which workloads stay on-prem (digital identity, citizen records?) vs public cloud (portals, collaboration, burst)? Why (data sovereignty, Data Protection and Privacy Act 2019)?
- Cloud connectivity: dedicated link (ExpressRoute/Direct Connect-style) vs IPSec VPN vs both? Latency/cost/availability trade-off.
- Justify private vs public vs hybrid against the requirements: availability, scale, security.

## (b) DC fabric
- Spine-leaf size (config.py), underlay (eBGP/OSPF), overlay (VXLAN-EVPN?), tenant isolation (VRFs/VLAN-VNI mapping).
- Where do firewalls and load balancers sit? Active/active vs active/standby?
- IP addressing plan: what ranges per zone (web, app, DB, mgmt, storage)? Draw it.
- Redundancy: dual ISPs, dual border leaves, MLAG/vPC, how fast is failover?

## (e) WLAN
- Standard: 802.11ax (Wi-Fi 6/6E) vs 802.11be (Wi-Fi 7)? Budget and client support in regional centres.
- Channel plan for 2.4/5/6 GHz: width, reuse pattern, DFS.
- Security: WPA3-Enterprise + 802.1X/RADIUS, guest isolation.
- Roaming: 802.11r/k/v, controller architecture.

## (f)/(g) 5G and 6G
- Public network slicing vs private 5G? Which slice for which service (payments = URLLC? mobile ID = eMBB? sensors = mMTC?).
- Where is MEC placed? Which services benefit?
- What is established 5G vs 6G research (be careful and cite sources).

## Diagrams required
- Hybrid cloud overview, DC topology (labelled), WLAN layout, 5G slice map. Use draw.io or Packet Tracer.
