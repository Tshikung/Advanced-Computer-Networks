# Project 2 – UCC Hybrid Cloud: Requirements Map

Source: UCU Advent 2026 Advanced Computer Networks take-home exam, Question Two (50 marks).
Report format: Trebuchet MS, 12pt, 1.5 spacing, justified; IEEE or Harvard; Turnitin < 20%.
Submit: report + code/GitHub/Colab link. Every student must evidence own contribution per milestone.

| Part | Marks | Deliverable | Evidence to produce | Folder |
|------|-------|-------------|---------------------|--------|
| a | 10 | Hybrid cloud architecture; public/private/hybrid roles + justification | Architecture diagram, comparison table, justification | 02_Architecture |
| b | 8 | DC fabric: spine-leaf, virtual networks, redundancy, load balancing, secure cloud link | Labelled topology diagram, addressing/VRF/VXLAN plan | 02_Architecture |
| c | 5 | North-south vs east-west analysis + traffic mgmt (QoS, ECMP, microsegmentation) | Traffic model, simulation output | 03_Implementation, 04_Testing |
| d | 5 | Scalability and HA strategy | Growth model, failover test results | 03_Implementation, 04_Testing |
| e | 8 | WLAN design: 802.11ax/be, channels, MIMO, beamforming, roaming, security | Channel plan, security design (WPA3-Enterprise/802.1X) | 02_Architecture |
| f | 9 | 5G strategy: architecture, slicing, mMIMO, beamforming, edge, eMBB/URLLC/mMTC mapped to services | Slice-to-service mapping table | 02_Architecture |
| g | 5 | 6G directions vs established 5G | Comparison table | 06_Report |

## Assumptions to state in the report (edit to your own)
- User/traffic volumes, number of regional centres, cloud provider (simulated, since no commercial cloud access)
- Compliance context (Uganda Data Protection and Privacy Act 2019)

## Suggested simulation (exam allows Python/SQLite when cloud is unavailable)
- Python: spine-leaf graph (networkx), ECMP path/link-failure tests, load-balancer algorithms, capacity growth model
- Optional: Packet Tracer / GNS3 screenshots for DC fabric and VPN to cloud

## Milestones (5 x 20 marks per exam rules) – confirm exact milestones with your lecturer
