# Design Assumptions and Constraints

**Project:** UCU Secure Multi-Campus Network  
**Version:** 1.0

## 1. Purpose
This document records information that is not specified in the examination but is needed to develop a coherent proposed architecture. Assumptions are provisional and must not be misrepresented as verified facts.

## 2. Facts Provided by the Case
- UCU has campuses in Kampala, Mbale and Gulu.
- Each campus has administrative offices, academic departments, computer laboratories, research centres, student accommodation and public Wi-Fi services.
- The current network is described as largely flat.
- Reported incidents include unauthorized access to departmental servers, malware infections, suspicious traffic and attempted interception of inter-campus communications.
- Management requires a secure, scalable and centrally manageable network that protects institutional information while allowing legitimate communication.

## 3. Provisional Design Assumptions
| ID | Assumption | Reason / impact |
|---|---|---|
| A-01 | Each campus will have a distinct IP address range. | Supports route summarization and campus identification. |
| A-02 | Comparable user/service categories may use consistent VLAN IDs across campuses, while using different campus subnets. | Simplifies documentation and administration. |
| A-03 | Inter-campus connectivity will use an IPsec site-to-site VPN over an available WAN/Internet underlay. | Provides confidentiality and integrity over an untrusted transport. |
| A-04 | Guest Wi-Fi will be isolated from internal university networks and permitted internet access only. | Limits exposure of institutional resources. |
| A-05 | Network management interfaces will be placed in a restricted management segment. | Reduces exposure of infrastructure control planes. |
| A-06 | Access between zones will be denied by default and explicitly permitted where required. | Implements least privilege. |
| A-07 | Centralized monitoring/logging will be logically available to the ICT/security function. | Supports detection and incident response. |
| A-08 | A simulation will represent selected functions rather than the full production environment. | Keeps implementation achievable within the examination period. |

## 4. Constraints
- The examination period is two weeks.
- The examination does not provide actual network diagrams or device inventories.
- Actual user counts, device counts, application dependencies and traffic volumes are unknown.
- Actual campus WAN providers, bandwidths, costs and service-level agreements are unspecified.
- Physical building layouts, cabling and wireless survey data are unavailable.
- Production deployment and procurement are outside the evidence available for this project.
- Some advanced security/NAC/IDS features may not be fully represented in the selected simulator.

## 5. Decisions Requiring Validation
1. Which campus, if any, hosts shared institutional services?
2. Are departmental servers centralized or distributed?
3. What applications and ports must be reachable between departments?
4. What WAN connectivity and public IP addressing are available?
5. What firewall, switching and wireless platforms are already owned?
6. What identity provider and endpoint-management systems are in use?
7. What availability, performance and recovery targets does UCU require?
8. What privacy, records-retention and regulatory requirements apply?

## 6. Treatment of Assumptions
Every assumption used in the architecture, configuration, simulation or report should be identified. If new information contradicts an assumption, update the design and record the change.
