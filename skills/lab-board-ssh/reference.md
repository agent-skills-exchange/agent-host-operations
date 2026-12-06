# Board transport patterns

## Private inventory contract

The operator's registry owns dated endpoint/alias/hostname, security class,
development-versus-production designation, login policy/profile, allowed access,
LAN/WLAN/VPN route, helper console endpoint, factory/device identity, credential
references, actual tools/OS/kernel/USB observations and evidence limits. Keep
credential values elsewhere. An inventory observation is not physical supply,
backend, throughput, recovery or runtime qualification.

Private registries and project wrappers are intentionally not shipped. The
example YAML illustrates record shape only; it has no implemented parser or
automatic secret resolution. Preserve separate profiles and explicit opt-in for
remote fleet or other owners' units. Never default to an unrelated board.

## Alias and host-key checks

Use stable aliases with an explicit identity and optional approved ProxyJump.
Inspect the alias's resolved route without dumping unrelated configuration.
OpenSSH with `BatchMode=yes`, `IdentitiesOnly=yes`, `StrictHostKeyChecking=yes`
and a short `ConnectTimeout` is appropriate once the exact key/identity is
independently verified. A banner or LAN keyscan alone is not trusted identity.
Connection timeout/liveness settings do not bound an actively running command.

Key creation or `ssh-copy-id` is credential provisioning, not a read-only probe.
Use only a separately authorised public key. An approved development bootstrap
may use `sshpass -e` with a narrowly injected credential; never put the password
in argv, tracked sidecars, logs or chat. Do not evaluate unreviewed resolver output
or inject all unrelated project secrets. Production/infrastructure defaults
remain independently controlled.

Verify `sudo -n true` when the requested operation requires already-authorised
noninteractive sudo. The original site had development-specific passwordless
sudo policy, not a portable blanket `NOPASSWD: ALL` recommendation. Any sudoers
change needs exact host/action approval, least privilege, restrictive file mode,
syntax validation with `visudo -c` and a restore path. Do not infer it from access.

## Multiplexing and bounded work

Use a private short control-socket directory, `ControlMaster=auto`, a finite
`ControlPersist`, and a stable `user@host:port` binding. Reuse it for SSH/scp when
the grant permits, and close only the task-owned master on completion. Do not
close a shared master or solve path-length issues by weakening key verification.
Where a grant requires fresh pinned-key checking, disable reuse for that command.

Prefer a single inspected remote bundle to many tiny calls. For logs, use an
approved bounded helper or small `docker logs --tail`/`--since` ranges, with an
overall deadline and output bound. Report whether a command was absent on the
observed PATH, not that it is definitely uninstalled; do not auto-upgrade tools.

Discovery order: private registry, bench asset/hostname, approved DHCP/DNS/MCP
inventory, then existing serial/shell evidence. Network scanning is separate
scope. Use bounded reachability/TCP tests; debug logging can expose metadata and
must be scoped. A reimage is not permission for blind known-hosts deletion.

## Helper-host serial

Verify the stable adapter interface with `udevadm info` and actual boot output.
Bind ser2net to localhost and the verified `/dev/serial/by-id/` interface. Both
human and agent may use the supported TCP route or bounded trace rather than
opening `/dev/ttyACM*` independently. Connector baud/format belongs to the actual
board profile. Finite sessions and traces remain required even where a transport
itself has no idle timeout.

A CP2105 console is distinct from an i.MX programming OTG interface; MCU-Link
debug/console paths are distinct again. VID/PID, current bus number, port or a
legacy banner cannot establish the exact board. Reconcile cable changes under
exclusive ownership; do not terminate someone else's minicom/screen session or
restart shared ser2net just because it reports the TTY already in use.

## Debug reset and actual power-on reset

For supported NXP development boards, LinkServer probe enumeration can identify
the exact selected probe; explicit serial selection is essential when several
are attached. `wiretimedreset` is a soft nRESET, not POR or boot-strap resampling.
Site flashing wrappers/build paths are not supplied here. The selected firmware,
board, probe ownership and write authority must already be verified.

For USB-only-powered targets, a reviewed uhubctl VBUS cycle may provide real POR.
Map the exact physical USB2 hub/location and every device sharing its power
domain first. Ganged power can affect multiple ports; forcing unsupported/ganged
switching is an explicitly reviewed exception, not a generic default. Avoid
cycling a paired USB3 domain or unrelated analyser, debugger, camera or live DUT.
Verify no barrel/OTG/other supply still feeds the board before claiming POR.

After the approved cycle, verify USB enumeration, selected probe and serial route
returned. USB location/probe serial is site configuration, never a package default.
`wirebootconfig` can drive reset-time control pins but does not replace VBUS POR
when the SoC samples boot straps only at power-on. Preserve recovery and report
uncertain power isolation or ownership instead of escalating a reset blindly.
