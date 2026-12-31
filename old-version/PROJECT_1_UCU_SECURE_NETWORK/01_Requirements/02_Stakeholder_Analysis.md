# Stakeholder Analysis

**Project:** UCU Secure Multi-Campus Network  
**Version:** 1.0

## 1. Purpose
This document identifies stakeholder groups implied by the case study and records their likely network interests. The case does not provide named individuals, formal ownership assignments or a verified organizational chart; roles below are functional stakeholder categories.

## 2. Stakeholder Register

| Stakeholder | Interest / Need | Proposed network consideration |
|---|---|---|
| University management | Protection of institutional information and continuity of university services | Security reporting, availability and risk oversight |
| ICT/network administrators | Secure and centrally manageable infrastructure | Dedicated management zone, controlled administrative access, centralized logs |
| Administrative offices | Access to authorized administrative systems | Restricted administration VLAN/zone and role-based access |
| Academic departments and staff | Access to teaching, learning and departmental services | Staff access with policy-controlled access to shared services |
| Students | Access to learning resources and internet services | Student VLAN/zone with restricted access to administrative and server networks |
| Research centres and laboratories | Access to research systems and resources | Research zone with controlled access to approved research services |
| Computer laboratories | Shared access for practical learning | Lab segmentation, endpoint controls and malware containment |
| Student accommodation users | Network access for residential users | Separate user segment and policy-controlled access |
| Guest/public Wi-Fi users | Internet access without access to internal university systems | Isolated guest zone with internet-only policy |
| Server/service owners | Availability and protection of departmental and institutional servers | Server zone, restricted inbound rules, logging and backups |
| Security/incident response personnel | Visibility of suspicious activity and ability to respond | IDS/IPS alerts, centralized log access and response procedures |

## 3. Stakeholder Needs and Conflicts
- Students and guests need usable connectivity, but should not receive unrestricted access to internal systems.
- Staff need access to institutional services, but access should be limited to their duties.
- Researchers may need specialized access to research resources; that access should not automatically extend to unrelated administrative systems.
- ICT administrators require privileged access to network devices, but their management sessions should be authenticated, authorized and logged.
- Management needs reliable services and security assurance without requiring unrestricted technical access.

## 4. Engagement and Validation
The proposed design should be validated with:
1. ICT/network administrators for topology, addressing, routing and operational feasibility.
2. Department/service owners for application access requirements.
3. University management for risk priorities and service availability expectations.
4. Representatives of staff, students and guest-service operations for connectivity needs.

These are recommended validation activities; the examination does not state that consultations have occurred.

## 5. Open Questions
- Which campus hosts central services, if any?
- Are departmental servers distributed across campuses?
- What are the actual user and device counts per campus?
- Which applications and ports must each department access?
- What identity directory, endpoint-management and NAC systems already exist?
- What are the current WAN providers, bandwidths and service-level commitments?
