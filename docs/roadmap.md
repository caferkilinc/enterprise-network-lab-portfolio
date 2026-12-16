# Six-stage roadmap

| Stage | Tracking issue | Status | Acceptance summary |
|---|---|---|---|
| 1. Connectivity, DHCP and DNS | [#1](https://github.com/caferkilinc/enterprise-network-lab-portfolio/issues/1) | 1A verified. 1B passed on PC-A | Two-way ping, distinct DHCP leases, HTTP by IP and DNS name |
| 2. VLANs, trunks, STP and routing | [#2](https://github.com/caferkilinc/enterprise-network-lab-portfolio/issues/2) | Planned | Four VLANs, port map, inter-VLAN tests, STP blocked-port evidence |
| 3. Branch, OSPF and failover | [#3](https://github.com/caferkilinc/enterprise-network-lab-portfolio/issues/3) | Planned | Before/after routes and paths, measured ping loss |
| 4. ACLs and SSH access | [#4](https://github.com/caferkilinc/enterprise-network-lab-portfolio/issues/4) | Planned | Access matrix with allowed/denied test pairs |
| 5. Packet analysis and troubleshooting | [#5](https://github.com/caferkilinc/enterprise-network-lab-portfolio/issues/5) | Planned | ARP/DHCP/DNS/TCP observations and five diagnosed faults |
| 6. Python inventory | [#6](https://github.com/caferkilinc/enterprise-network-lab-portfolio/issues/6) | Planned | Configuration-to-CSV inventory and duplicate-IP detection |

Stages run in order. Stage 1 remains open for two distinct leases, bidirectional ping evidence and persistence checks. [PC-A results](../evidence/branchready/kabul.md). The first public release demonstrates stage 1A.

## Address plan

| Site / purpose | Target VLAN | Subnet | Gateway |
|---|---|---|---|
| Headquarters staff | 10 | 10.10.10.0/24 | 10.10.10.1 |
| Headquarters servers | 20 | 10.10.20.0/24 | 10.10.20.1 |
| Headquarters guests | 30 | 10.10.30.0/24 | 10.10.30.1 |
| Headquarters management | 99 | 10.10.99.0/24 | 10.10.99.1 |
| Branch staff | 10 | 10.20.10.0/24 | 10.20.10.1 |

VLAN IDs are future segmentation targets. The two VLAN 10 networks will be separate local networks joined by routing. Transit links will receive separate subnets in stage 3.

The 1B targets are DHCP leases 10.10.10.100–10.10.10.199, server 10.10.20.53 and DNS record portal.lab.test → 10.10.20.53. These target values do not imply a passing service test.

## Working method

**Issue → phase branch → commit → pull request → owner review → merge**.

Each small lab step records its purpose, commands, expected result, observed result and evidence. Incomplete milestones stay in draft pull requests. New lab binaries are reviewed before publication. Live SSH automation, Wireshark, a dedicated firewall and VPN are reserved for a later version.
