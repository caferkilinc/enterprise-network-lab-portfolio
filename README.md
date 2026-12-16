# Secure and Redundant Enterprise Network Lab

A hands-on Cisco Packet Tracer project by [Cafer Tayyar Kılınç](https://github.com/caferkilinc), focused on network engineering and troubleshooting. I am building a small headquarters-and-branch network in six stages.

## BranchReady · 16 December 2026

**PC-A passed all three acceptance checks.** The router assigned `10.10.10.100/24` with gateway `10.10.10.1` and DNS `10.10.20.53`. The same HTTP page loaded by IP and by `portal.lab.test`.

| Check | Observation |
| --- | --- |
| [DHCP](evidence/branchready/kanit/once/T03.txt) | The client address matched the router binding. |
| [HTTP by IP](evidence/branchready/kanit/once/T04.txt) and [by name](evidence/branchready/kanit/once/T05.txt) | Both showed the Packet Tracer welcome page and the same four links. |
| [DNS fault and recovery](evidence/branchready/dns-deneyi.md) | With DNS off on a separate copy, HTTP by IP worked and the lookup timed out three times. Restoring DNS restored access by name. |

[Acceptance report](evidence/branchready/kabul.md) · [Handover checklist and demo (Turkish)](docs/branchready.md) · [Python CLI](tools/branchready.py)

Reproduce the report from the recorded observations using Python 3.9+ offline.

```sh
python3 tools/branchready.py evidence/branchready/sonuc.json
python3 -m unittest discover -s tests -v
```

The CLI checks for evidence files. A reviewer compares the observations with those files. Stage 1 remains open for a second DHCP lease, bidirectional ping records and persistence checks.

## Earlier 1A milestone

Two PCs exchanged **4/4 ICMP replies in each direction, with 0% loss**. The saved lab was reopened and the tests repeated on **3 December 2026** using Packet Tracer **9.0.1 on macOS**.

[Open the validated lab](labs/01a-temel-baglanti.pkt) · [PC-A → PC-B output](evidence/01a-pc-a-to-b.txt) · [PC-B → PC-A output](evidence/01a-pc-b-to-a.txt)

![Validated 1A topology — schematic](docs/topology-01a.svg)

## What I have done

- Built the access network with a Cisco 2960 switch and two PCs.
- Assigned static IPv4 addresses and tested connectivity in both directions.
- Configured two router LAN interfaces in the next working lab and inspected their status and connected routes. [Actual router readback](evidence/01b-router-readback-2026-12-03.txt).
- Documented observed results, incomplete settings and the next tests.

## Reproduce the 1A ping test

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
| Staff-to-server forwarding | PC-A reached SRV-01 over HTTP |
| DHCP | PC-A verified. PC-B pending |
| Server IPv4, DNS and HTTP | Verified on PC-A, including DNS recovery |
| VLANs, trunks and STP | Planned |
| Branch OSPF and failover | Planned |
| Guest isolation and restricted SSH | Planned |
| Packet analysis, five fault exercises and Python inventory | Planned |

This public milestone includes the validated **1A `.pkt`** and selected evidence from the later working lab. The **1B `.pkt` is not included in this release**. Security controls and redundancy remain future milestones.

[Six-stage roadmap and GitHub issues](docs/roadmap.md) · [Release notes and evidence provenance](docs/release-notes.md)
