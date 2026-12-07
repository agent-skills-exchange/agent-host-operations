# Conditional dependencies

Reading guidance needs no host connection. Offline collection validation uses
Python3.11+ standard library and the separately pinned marketplace checker.
The manifest declares Linux operator-host method availability, not compatibility
with every target OS, installed runtime or hardware configuration.

Operator procedures conditionally use OpenSSH, iproute2, NetworkManager/WireGuard,
Proxmox/QEMU/LXC, systemd, Docker, GitHub CLI/API, rsync/tar, nftables, OpenZFS,
SMART tools or chrony. GPU/CAD, Home Assistant/Bluetooth and desktop notification
observations are optional version-specific leads requiring their own tool/vendor
qualification; no compute workload or physical integration is shipped here.

Actual host/account/resource inventory, scoped credential resolver, key registry,
action verifier, Git wrapper, CI locks/hooks, private site executors and memory
services are external operator-owned dependencies. No credentials, portable
implementation, installer, live helper, public fixture of household state or
automatic fallback is supplied. Optional tool declarations do not authorise
installation or operation. Missing scope, trusted identity, recovery or a required
private integration stops the selected action.
