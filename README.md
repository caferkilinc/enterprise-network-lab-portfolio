# Secure and Redundant Enterprise Network Lab

A hands-on Cisco Packet Tracer project by [Cafer Tayyar Kılınç](https://github.com/caferkilinc), focused on network engineering and troubleshooting. I am building a small headquarters-and-branch network in six stages.

**Verified milestone:** two PCs exchanged **4/4 ICMP replies in each direction, with 0% loss**. The saved lab was reopened and the tests repeated on **3 December 2026** using Packet Tracer **9.0.1 on macOS**.

[Open the validated lab](labs/01a-temel-baglanti.pkt) · [PC-A → PC-B output](evidence/01a-pc-a-to-b.txt) · [PC-B → PC-A output](evidence/01a-pc-b-to-a.txt)

![Validated 1A topology — schematic](docs/topology-01a.svg)

## What I have done

- Built the access network with a Cisco 2960 switch and two PCs.
- Assigned static IPv4 addresses and tested connectivity in both directions.
- Configured two router LAN interfaces in the next working lab and inspected their status and connected routes. [Actual router readback](evidence/01b-router-readback-2026-12-03.txt).
- Documented observed results, incomplete settings and the next tests.

## Reproduce the verified result

1. Download this repository. In Packet Tracer, choose **File → Open** and select `labs/01a-temel-baglanti.pkt`.
2. Use **Realtime** mode and wait for the links to turn green.
3. Under **PC → Desktop → IP Configuration**, check PC-A `10.10.10.11`, PC-B `10.10.10.12`, both with mask `255.255.255.0`. A gateway is unnecessary for this same-subnet test.
4. In **PC-A → Desktop → Command Prompt**, run `ping 10.10.10.12`. On PC-B, run `ping 10.10.10.11`.
5. Expected: 4 sent, 4 received, 0 lost each way. Record actual results. Keep any initial loss during ARP learning and record the repeat separately.

## Current scope and next steps

| Capability | Status |
|---|---|
| Static addressing and two-way same-subnet ping | Verified |
| Router LAN interfaces and two connected /24 routes | Verified readback in the next working lab |
| Staff-to-server forwarding | Router portion configured; end-to-end test pending |
| DHCP | Partially configured; pool options and lease tests pending |
| Server IPv4, DNS and HTTP | Planned; server address is not yet configured |
| VLANs, trunks and STP | Planned |
| Branch OSPF and failover | Planned |
| Guest isolation and restricted SSH | Planned |
| Packet analysis, five fault exercises and Python inventory | Planned |

This public milestone includes the validated **1A `.pkt`** and selected evidence from the later working lab. The **1B `.pkt` is not included in this release**. Security controls and redundancy remain future milestones.

[Six-stage roadmap and GitHub issues](docs/roadmap.md) · [Release notes and evidence provenance](docs/release-notes.md)
