# Existing System Assessment

**Project:** UCU Secure Multi-Campus Network  
**Version:** 1.0

## 1. Assessment Basis
This is a preliminary assessment based on the examination case study, not a physical or configuration audit of UCU's live network.

The case states that UCU has campuses in Kampala, Mbale and Gulu; that the network is largely flat; and that incidents have included unauthorized access to departmental servers, malware infections, suspicious traffic and attempted interception of inter-campus communications.

## 2. Preliminary Findings

| Ref | Finding stated or implied by the case | Security concern | Possible consequence |
|---|---|---|---|
| F-01 | The network is largely flat | Insufficient separation between user groups and systems | Unauthorized lateral access and broader impact of a compromised endpoint |
| F-02 | Unauthorized access to departmental servers has occurred | Server access controls or network restrictions may be inadequate | Exposure, alteration or disruption of departmental information |
| F-03 | Malware infections have occurred | Endpoint protection, patching, segmentation or containment may be insufficient | Malware spread, service disruption or data compromise |
| F-04 | Suspicious traffic has been observed | Monitoring, detection or investigation may be insufficient | Threats may remain undetected or uncontained |
| F-05 | Attempts to intercept inter-campus communications have occurred | Inter-campus traffic may traverse untrusted links without adequate protection, or protection may be targeted | Confidentiality or integrity of communications may be compromised |

## 3. Additional Risks to Validate
The case does not confirm the following conditions. They should be investigated rather than asserted as existing facts:
- Whether guest Wi-Fi is isolated from internal networks.
- Whether privileged network administration uses dedicated management paths and strong authentication.
- Whether endpoint compliance checks or NAC are currently deployed.
- Whether firewalls, IDS/IPS and centralized log collection already exist.
- Whether campus WAN links have redundancy.
- Whether server backups and recovery exercises are performed.

## 4. Recommended Assessment Activities
If access to the actual environment were available, an authorized assessment would include:
1. Obtain current physical and logical network diagrams.
2. Inventory routers, switches, firewalls, wireless controllers/APs, servers and endpoints.
3. Review VLANs, IP subnets, routing tables, ACLs and firewall rules.
4. Review inter-campus WAN design and encryption settings.
5. Review identity, authentication, privileged access and remote-access controls.
6. Review endpoint protection, patch status and NAC posture.
7. Review IDS/IPS alerts, network flow records, system logs and incident records.
8. Conduct approved vulnerability and segmentation tests within a defined scope.

## 5. Preliminary Risk Priorities
The flat-network condition and reported unauthorized server access deserve high attention because they can enable or indicate access beyond a user's legitimate role. Malware containment, inter-campus encryption and monitoring should also be prioritized.

A formal likelihood-impact risk rating requires more evidence than the examination provides.

## 6. Limitations
No live network access, device configurations, vulnerability scan results, incident reports, user counts, traffic captures or asset inventory were supplied. This assessment therefore distinguishes case-study facts from risks requiring validation.
