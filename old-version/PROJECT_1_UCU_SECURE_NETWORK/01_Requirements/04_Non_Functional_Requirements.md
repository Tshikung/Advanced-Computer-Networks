# Non-Functional Requirements

**Project:** UCU Secure Multi-Campus Network  
**Version:** 1.0

## 1. Purpose
Non-functional requirements describe the quality attributes and operational characteristics expected of the proposed network.

## 2. Quality Requirements

| ID | Quality attribute | Requirement / design expectation | Verification approach |
|---|---|---|---|
| NFR-01 | Confidentiality | Sensitive institutional traffic shall be protected from unauthorized disclosure, including over inter-campus links. | Review encryption design and VPN configuration |
| NFR-02 | Integrity | Security controls shall reduce the risk of unauthorized modification of network traffic and institutional data. | Review authenticated/encrypted communication and access controls |
| NFR-03 | Availability | The architecture should reduce single points of failure for important connectivity and services where feasible. | Review redundancy design and perform failover analysis/simulation |
| NFR-04 | Scalability | The design should accommodate additional users, devices, services and campus growth without requiring a complete redesign. | Review addressing, VLAN and capacity approach |
| NFR-05 | Performance | Security controls should be placed and sized to avoid unnecessary bottlenecks; actual throughput targets require measurement and stakeholder agreement. | Measure lab latency/throughput where tools permit |
| NFR-06 | Manageability | Network configuration, monitoring and security administration should be centrally coordinated where feasible. | Review management architecture and operational procedures |
| NFR-07 | Reliability | Network components and links should be selected and configured to support stable operation and fault recovery. | Review redundancy and recovery tests |
| NFR-08 | Auditability | Administrative actions and security-relevant events should be logged and reviewable. | Inspect sample logs and audit procedures |
| NFR-09 | Interoperability | The design should use widely supported networking and security standards where practical. | Review protocol and technology choices |
| NFR-10 | Usability | Staff, students and guests should receive the connectivity appropriate to their roles without unnecessary complexity. | Walk through representative access scenarios |

## 3. Security Principles
The design should apply:
- Least privilege.
- Defense in depth.
- Segmentation and controlled trust boundaries.
- Strong authentication for privileged and remote access.
- Encryption for traffic crossing untrusted networks.
- Secure configuration and timely patching.
- Centralized logging and accountable administration.

## 4. Quantitative Targets
The examination does not provide numerical targets for uptime, latency, throughput, recovery time, recovery point, concurrent users or growth rate. These values must not be presented as measured UCU requirements. They should be proposed only as clearly labelled design targets after stakeholder validation and capacity analysis.
