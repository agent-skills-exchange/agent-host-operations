# Dedicated-server recovery evidence

## Scope and credential diagnosis

Keep account/server IDs, addresses, SSH/provider identity records, credential
references, actual network/storage layout and recovery assets private. Another
account's working credential is not a substitute. For an unexpected401, compare
the freshly captured credential and resolver result content-blind in the trusted
local mechanism; never print values or treat stale-cache behavior as proof a
password is invalid. No resolver or comparison helper is supplied here.

One bounded authorised GET `/server` can establish that credential's actual API
authentication, not authority to reset, rotate secrets or contact support. A
read-only diagnostic grant does not expand after a successful login.

## Pre-wipe disk and host evidence

Bind the exact Robot resource, addresses, independently trusted SSH key and
host/storage identity. Prove whether guests or recoverable data exist. Preserve
off-host rebuild/configuration and usable data backups before destructive work.
An existing snapshot or surviving mirrored disk is not an independent backup.

Auction disks are unknown until each physical drive has full SMART evidence.
Inspect `smartctl -x`, raw attributes5/197/198/199, power-on hours, extended test
log/interface errors and actual ZFS read/write/checksum state. Overall PASSED
does not hide material raw anomalies. Retain private model/serial/counter facts;
an anomaly is a stop/briefing/draft trigger, not permission to contact the vendor.
Any accepted non-production risk needs an explicit decision, not an installer
default or assumed production suitability.

## Rescue and installation lessons

The source's historical Rescue/QEMU and Proxmox8.4 behavior is not qualification
of today's firmware/image. Confirm actual versions and supported method first.

- A soft reboot can fail to enter Rescue PXE. Verify real boot state; a Robot
  power-cycle is a separate approved host-wide action, never an automatic man call.
- Use a separately justified IPv4 route when actual IPv6 fetches fail; diagnose
  rather than silently disable an address family or infer all IPv6 is broken.
- Assembled software arrays may conflict with a QEMU installer. Inventory exact
  disk ownership and approve any mdadm stop; do not stop host/guest storage merely
  because an installer stalls at an initial-ramdisk message.
- A remastered auto-install ISO may need console=ttyS0 for visible nographic
  progress instead of quiet splash. Verify exact source/media and resulting boot.
- Historical Proxmox8.4 rejected an interface-name-pinning stanza and required
  MAC filtering. A QEMU virtio NIC name is not the physical cold-boot interface.
  Verify udev ID_NET_NAME_ONBOARD and actual bridge/management mapping before
  leaving Rescue; do not copy private interface names from another server.
- Root-on-ZFS may require the actual compatible OpenZFS module/pool import to
  repair physical interface config after installation. These are privileged
  storage changes, not generic unattended preflight steps.
- Disarm Rescue and verify the normal installed boot under the approved path.
  Authenticate any changed host key independently; do not blindly delete a pin.
  Use supported completion events/explicit monitoring, not model polling.

Hetzner installimage software RAID is not proof of mirrored Proxmox root-on-ZFS.
Prefer the official ISO and available remote-console/media path, or a separately
validated manual Rescue method. Confirm ZFS mirror health, expected boot device,
management/firewall and a real workload once—not merely a wrapper/listening port.

## Post-restore and drive replacement

For journald-only hosts the reviewed fail2ban backend may be systemd. Verify
effective protection, not just an installed service. Close direct public SSH only
after the approved jump/VPN and independent recovery paths actually work.

Plan for complete host loss before drive replacement even if the vendor expects
only one mirror member to change. Preserve minimum off-host rebuild/configuration
and data evidence. Do not rely solely on the surviving ageing member.

After the provider reports completion, make one bounded acceptance pass:
physical serial changed, both disks have fresh SMART baselines, normal boot,
expected zpool mirror members, completed resilver and zero read/write/checksum
or known data errors. A returning ping/login page or downtime ending is not
replacement/mirror recovery acceptance. Later running resilver needs its own
supported completion wait, not unscheduled repeated checks.

## Management access and stateless Robot firewall

Changing a port reduces scan noise but is not access control. Preserve the
internal Proxmox port while restricting the selected external management path;
block unintended direct public access. When the host firewall must see the real
administrator source, a proxied DNS/CDN route can invalidate the design; choose
the approved DNS-only/VPN/proxy strategy deliberately. No DNS write is granted.

Robot's dedicated-server firewall is a stateless packet filter in this procedure.
An inbound allowlist still needs protocol-correct replies for permitted egress.
For an explicitly reviewed source-restricted host:

1. Bind approved stable administrator source CIDRs to only the required SSH and
   external management ports. Dynamic residential sources may fit an approved
   VPN better than continually widening public CIDRs.
2. Design TCP ACK reply rules for the host's actual ephemeral destination range;
   the historical Debian example used32768–65535, not a universal kernel default.
3. Account for UDP DNS/NTP reply source ports53/123 and the actual destination
   ranges; do not assume a stateful return path exists.
4. Include required ICMP and, when IPv6 is enabled, actual ICMPv6 neighbour
   discovery/path-MTU. An IPv4 ICMP rule is not an IPv6 substitute.
5. Preserve the existing reviewed egress policy. Historical output-allow-all is
   not permission to replace a narrower policy or broaden networking.
6. Apply administrator allowlists/address-family controls symmetrically. A public
   AAAA route without equivalent IPv6 restrictions bypasses IPv4-only protection.
   Historical `filter_ipv6` settings must be validated on the actual API/version.
7. Preserve applicable provider recovery-system access (`whitelist_hos` in the
   historical API) and independently tested out-of-band console access.

Do not append narrow rules below a broad Allow all and call the boundary secured.
Any removal/replacement is a reviewed security change, not automatic cleanup.
Inspect returned rule count, sources, ports, address-family/recovery flags and
absence of broad unintended acceptance, not only an active status flag.

Treat in-process as transitional. Validate actual workload startup once from an
approved source: SSH, management HTTPS, outbound DNS and real time synchroniser.
Use a genuinely independent negative vantage point; approved-source success does
not prove denial elsewhere. A later active transition needs supported completion
or an explicitly requested check, not repeated model polling.

Keep host-side defence in depth in its own named nftables table/service where
appropriate. A reload must not flush unrelated Proxmox/guest policy. Test before
closing the existing administrative session and retain a proved recovery path.
No template here performs firewall changes or certifies a live ruleset.
