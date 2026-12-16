# BranchReady · 16 December 2026

[PC-A acceptance](../evidence/branchready/kabul.md) covers one simulated client. Evidence consists of selected command output and browser observations. Both occurrences of the simulated client hardware address in the new DHCP transcript use the same placeholder. The [first attempt](../evidence/branchready/kanit/ilk-deneme.txt) and the later [controlled DNS outage](../evidence/branchready/dns-deneyi.md) are separate events. The 1B binaries remain private.

# Initial public milestone — 3 December 2026

## Evidence provenance

The 1A Packet Tracer file was originally tested on 25 November 2026. For this release it was reopened in Packet Tracer 9.0.1 on macOS, and both ping directions were repeated on 3 December. The evidence text files transcribe the actual PC command-prompt output. Both tests returned 4/4 replies with 0% loss; all reported round-trip times were below 1 ms.

The topology SVG is a schematic of that lab. It is not a simulator screenshot. The separate 1B router text is actual readback from the later working lab, with the incomplete DHCP pool, absent startup configuration and empty server IPv4 fields documented. The later `.pkt` is outside this release.

## Reviewed publication scope

This repository starts with a fresh Git history and GitHub noreply commit identity. It contains only the selected lab, evidence and documentation listed in the initial commit. No earlier branches or commit metadata were imported.

The selected 1A binary was opened and inspected: User Profile uses default Guest with empty email/notes; PC addresses are 10.10.10.11/24 and 10.10.10.12/24 with no gateway; switch running configuration is the baseline with no credential directive; startup-config is absent. The binary is unchanged from the original validated lab.

SHA-256 of `labs/01a-temel-baglanti.pkt`:

```text
1b6d85705ff07ca4268923c7912ab9bc050c25c5b45ed7fec4289f66e2444653
```

Text and raw-byte checks found no credential patterns, private email address or home-directory path in the published files. The embedded-data review covers the visible profile and network settings described above; it is not a formal audit of Packet Tracer's proprietary file format.

## Limits

The verified pings demonstrate same-subnet ICMP connectivity. Inter-VLAN forwarding, DHCP leases, DNS/HTTP, OSPF failover, guest isolation and Python inventory are not complete in this milestone. A default gateway is unnecessary for the 1A test. No real company infrastructure or production configuration is included.
