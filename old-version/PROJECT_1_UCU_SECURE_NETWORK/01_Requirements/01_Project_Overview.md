# Project Overview
## Design of a Secure Multi-Campus Network Infrastructure for Uganda Christian University

**Project:** UCU Secure Multi-Campus Network  
**Course:** Advanced Computer Networks  
**Institution:** Uganda Christian University (UCU)  
**Campuses in scope:** Kampala, Mbale and Gulu  
**Document status:** Initial requirements baseline  
**Version:** 1.0

## 1. Background
Uganda Christian University operates campuses in Kampala, Mbale and Gulu. The examination case states that each campus has administrative offices, academic departments, computer laboratories, research centres, student accommodation and public Wi-Fi services.

The case describes the existing network as largely flat. Reported security incidents include unauthorized access to departmental servers, malware infections, suspicious traffic and attempted interception of communications between campuses.

## 2. Problem Statement
The existing flat network arrangement does not provide sufficient logical separation between user groups, departments and institutional services. This can increase the opportunity for unauthorized access and lateral movement, complicate containment of malware, and expose inter-campus communications to interception if those communications are not adequately protected.

UCU therefore requires a secure, scalable and centrally manageable network design that protects institutional information while allowing legitimate communication between users, services and campuses.

## 3. General Objective
To design and validate a secure, scalable and centrally manageable multi-campus network architecture for UCU.

## 4. Specific Objectives
1. Assess the security weaknesses and risks in the existing network scenario.
2. Design network segmentation using VLANs or equivalent technologies.
3. Define security zones for administration, students, research laboratories, servers and guest users.
4. Specify firewall placement and least-privilege access-control policies.
5. Design secure inter-campus communication and authorized remote access.
6. Propose network-based and host-based intrusion detection and prevention.
7. Develop a Network Access Control (NAC) implementation plan.
8. Define centralized monitoring, incident response and recovery procedures.
9. Test selected design behaviours in a suitable simulation or lab environment.

## 5. Project Scope
### Included
- Kampala, Mbale and Gulu campus network design.
- Logical segmentation and proposed VLAN/IP addressing.
- Security zones and inter-zone access policies.
- Firewall and ACL policy design.
- Site-to-site IPsec VPN design and remote-access VPN policy.
- IDS/IPS strategy.
- NAC onboarding and quarantine approach.
- Centralized logging, monitoring, incident response and recovery.
- Topology diagrams, implementation artefacts and test evidence.

### Excluded or not confirmed by the case
- Procurement, installation and production commissioning of physical equipment.
- A verified inventory of UCU's existing routers, switches, firewalls, servers and links.
- Actual campus floor plans, cable routes, bandwidth figures and user/device counts.
- Changes to live UCU infrastructure.
- Claims that the proposed design has been deployed in production.

## 6. Expected Deliverables
1. Existing-network security assessment.
2. Proposed multi-campus architecture and labelled topology.
3. VLAN and IP addressing plan.
4. Firewall, ACL and VPN policy.
5. IDS/IPS strategy.
6. NAC implementation plan.
7. Monitoring, incident response and recovery framework.
8. Simulation/configuration files, test results and screenshots where applicable.
9. Technical report with references.

## 7. Success Criteria
The design will be considered successful when:
- Each required campus and security zone is represented.
- Inter-campus communication is protected by a justified secure design.
- Inter-zone access is explicitly controlled using least privilege.
- Guest and untrusted devices are separated from protected institutional resources.
- Detection, containment, investigation and recovery are addressed.
- Key design requirements have corresponding verification tests.
- Assumptions, limitations and evidence are clearly documented.

## 8. Source and Assumption Note
The campus names, campus facilities, flat-network description and reported incidents are taken from the UCU case study in the Advanced Computer Networks examination. Detailed device counts, existing configurations, traffic volumes, budgets and physical infrastructure are not supplied. Any values introduced later are design assumptions and must be labelled as such.
