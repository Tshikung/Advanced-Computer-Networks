# Functional Requirements

**Project:** UCU Secure Multi-Campus Network  
**Version:** 1.0

## 1. Purpose
Functional requirements define what the proposed network and its security services must do. Requirements below translate the examination case into designable and testable capabilities.

## 2. Requirements

| ID | Requirement | Priority | Verification approach |
|---|---|---|---|
| FR-01 | The design shall connect the Kampala, Mbale and Gulu campus networks. | Must | Review topology and test permitted inter-campus reachability in the lab |
| FR-02 | The design shall logically segment user groups and services using VLANs or equivalent technologies. | Must | Inspect VLAN/segment configuration and membership |
| FR-03 | The design shall define separate security zones for administration, students, research laboratories, servers and guest users. | Must | Review zone and subnet mapping |
| FR-04 | The design shall control communication between security zones using firewall rules and/or ACLs. | Must | Run permitted and denied traffic tests |
| FR-05 | The design shall provide firewall protection at appropriate network boundaries. | Must | Review topology and firewall policy |
| FR-06 | The design shall support secure site-to-site communication between campuses. | Must | Review IPsec design and test tunnel connectivity in a lab where supported |
| FR-07 | The design shall define secure remote-access arrangements for authorized users. | Should | Review remote-access VPN authentication and authorization policy |
| FR-08 | The design shall apply least-privilege access to institutional resources. | Must | Review rule matrix and test representative access cases |
| FR-09 | The design shall include network-based IDS/IPS capabilities or a justified equivalent strategy. | Must | Demonstrate or document alert/prevention test cases |
| FR-10 | The design shall include host-based detection for relevant servers and endpoints. | Should | Review endpoint/server monitoring plan |
| FR-11 | The design shall define signature-based and anomaly-based detection approaches. | Must | Review detection strategy and sample scenarios |
| FR-12 | The design shall define NAC handling for staff, student, unregistered, guest, infected/non-compliant and privileged devices. | Must | Review NAC decision matrix and onboarding scenarios |
| FR-13 | The design shall provide centralized collection and review of relevant security logs. | Must | Demonstrate sample log forwarding or document the logging architecture |
| FR-14 | The design shall define security alerting, incident classification, containment, investigation and restoration procedures. | Must | Review incident-response workflow and scenario walkthrough |
| FR-15 | The design shall allow legitimate communication between users and services while blocking unauthorized communication. | Must | Execute an allow/deny test matrix |

## 3. Key Access-Control Scenarios
The detailed policy must be based on confirmed application requirements. At minimum, it should evaluate these scenarios:

| Source | Destination | Initial policy intention |
|---|---|---|
| Guest users | Internal university networks | Deny |
| Students | Administrative/finance servers | Deny unless a documented service requires limited access |
| Staff | Authorized institutional applications | Allow required services only |
| Researchers | Approved research systems | Allow required services only |
| Network administrators | Network-management interfaces | Allow from approved management paths only |
| Campus network | Other campus network | Allow only approved services through protected inter-campus connectivity |

“Allow” must be implemented with specific source, destination, protocol/port and authentication conditions where applicable. Avoid broad any-to-any rules.

## 4. Requirement Notes
- VLANs provide logical segmentation but do not, by themselves, enforce all required security policies.
- Inter-VLAN routing must be controlled by ACLs, firewalls or equivalent policy enforcement.
- The exact application ports, user groups and server dependencies require validation with UCU.
