# Host access methods and operational limits

## Canonical identity and accounts

Keep actual inventory private, with stable asset/account/parent identifiers,
canonical source pointers and collection freshness. Known entries are navigation,
not complete inventory, lifecycle support, backup proof or deployed monitoring.
Load the operator's current infrastructure scope before inventory/advisory work;
do not silently omit a second account, workstation, physical host or guest workload.
An explicit account deferral remains a deferral, not an invitation to discover it.

Hypervisor and guest may have the same hostname. Verify OS, virtualisation role,
host key, target port and guest identity through the approved route. A public
non-default SSH port can land in a VPN guest rather than its hypervisor. Multiple
addresses on one guest are not necessarily multiple machines. Never copy account
credentials, aliases, organisation labels or administrator permissions between sites.

For off-site access, verify the approved split-tunnel route before restarting a
dependent SSH tunnel. Preserve never-default routing and scoped DNS search rather
than a catch-all domain that steals unrelated DNS. No handshake may mean the
remote peer is down; do not repeatedly bounce a healthy local path or invent a
new VPN. Actual profiles, routes, keys and endpoints stay private.

VPN reachability, SSH tunnel listener, authenticated MCP initialize and healthy
stdio child/tool execution are separate facts. A listening proxy can outlive a
dead child; a successful public initialize is not tool health. Use the actual MCP
protocol/version rather than inventing a /healthz route. A Streamable HTTP GET
can open an event stream and is not a cheap one-shot health probe. Diagnose the
selected backend only; no model polling or background watcher is implied.

Personal and shared memory services remain separate. Do not copy their contents
or credentials into workers/templates, merge palaces or expose a personal listener
on the LAN. Frozen rollback trees are not the live authoritative memory service.
Read-only MCP mode must actually block writes even when discovery lists write
proxies. Package/interpreter pins and tool-list reload behavior need qualification
on the actual host; old versions/tool-count observations are not current guarantees.

## CI registration, scheduling and capacity

Repository runner registrations and organisation runners are different API views.
An empty GET /repos/{owner}/{repo}/actions/runners result does not prove there is
no organisation runner. Use the organisation runner and runner-group views,
including the selected repository's scheduling access, under actual credential
scope. A403 means visibility is unknown, not absence or denial of runner access.

Establish runner existence, live listener health, physical guest identity,
organisation, labels and repository/group access separately. A generic name or
default Linux/X64 labels cannot bind a heavy job to a particular host. Do not
route required CI to an unverified custom label, provision a replacement, broaden
credentials or fall back to another runner provider merely because a view is empty.
Public/fork-originated jobs remain untrusted even on organisation-owned hardware.

Shared hardware does not transfer organisation authority: separate registrations,
services, workspaces and credentials. Where a host-wide CI lock and synchronous
start/completion hooks exist, hold that existing lock for the entire heavy phase,
including direct jobs. Do not bypass hooks, alter lock permissions or stop another
job. Absence of a formal mutex elsewhere is a gap: agents still serialize heavy
CPU/GPU/disk work and must not claim enforcement that is not installed.

The source site's workstation is orchestration/light-work only: its no-local
Yocto/BitBake/KAS task/build rule includes local containers. Preserve the private
build-host policy when selecting an authorised remote build guest, not the
hypervisor. Check executor coverage, capacity, memory cap, free disk/inodes,
existing heavy processes and required storage/lock policy. An unsuitable/busy
remote guest is a blocker, not automatic workstation fallback. A path on the same
root filesystem is not capacity isolation. Keep large source/cache/build/Docker
data on the site's designated storage; retain active jobs and their output.

An OOM may kill the runner as well as a compiler: distinguish actual guest memory
from the configured host cap, service health and queued-job scheduling. Restart
or dependency repair requires its own live scope, followed by one real startup
validation. Historical Android toolchains may need legacy libraries; determine
the pinned compiler ABI instead of guessing a modern equivalent.

Do not stack GPU rendering with inference on the same constrained device, two
writers to fixed output names or concurrent destructive syncs to one destination.
Use separate job directories and the existing serialization owner. Identify GPU
vendor/driver/runtime ABI before choosing compute packages; installed packages or
a display name do not prove compatibility. Preserve disabled workload restrictions.
Large CAD/STEP intake belongs on the approved compute route, not a local fallback;
bounded body/finite-bbox intake avoids needless per-feature tessellation.
FreeCAD AppImage launcher/headless Qt behavior and optional mesh backends depend
on the actual installed build; old AppRun/freecadcmd/xvfb and Netgen observations
are diagnostic leads, not shipped tool support.

## Bounded diagnosis under load

Use connection and total execution deadlines on remote calls. Nested SSH through
a saturated management layer can hang even while the guest workload is healthy.
An independently authorised host-side short detached operation needs an exact
target, durable result/log and bounded execution/recovery; nohup alone supplies
neither a deadline nor permission. A disconnected wrapper is not stopped work.

Prefer one bounded, prioritised probe. Management commands such as pct status or
pct exec may themselves block: a qualified host PID namespace/lxc-info/nsenter
route can establish guest process or mounted-dataset evidence without that layer.
It is a privileged alternative requiring actual scope, not an automatic bypass.
Use constant-time log size/mtime or bounded tails, not whole growing-log line
counts. Unknown fields, nonzero probe status and timeouts mean lost observability,
not proof that the host/build failed. Avoid expensive disk scans, bitbake -e or
cleansstate during a loaded build. Do not retry the same unresponsive path.
Historical periodic readiness suggestions do not override the current no-polling
rule; monitoring needs explicit scheduling authority and supported timers/events.

For desktop notification callbacks, return false explicitly from a one-shot
GLib idle callback. A truthy notification show result can reschedule the callback
indefinitely. This lesson does not install or start a tray monitor.

## Runtime replacement, isolation and recovery

Before replacing a service container, inventory more than Config/HostConfig:
image, mounts, network membership, runtime-injected/writable-layer files and
rollback dependencies. A dispatcher entrypoint can exist only in the writable
layer. Identical Docker settings do not reconstruct it. Verify required bytes and
isolated reconstruction/rollback before removing the original; never remove the
sole recovery copy to test a hypothesis. Run diagnostics from a working directory
accessible to the execution identity rather than broadening permissions/groups.
Compare security settings deliberately; a representation equivalence must reject
real posture changes and cannot waive authority. Local runtime faults are not
automatically an application/cloud-publication fault.

Nested systemd NAMESPACE/status226 failure can arise from an inner hardening
directive requesting an operation the unprivileged outer boundary correctly
denies. Do not enable nesting, grant capabilities, make the guest privileged or
relax AppArmor/seccomp to make startup succeed. Even removal of an inner directive
requires the explicit security-posture review/approval: threat, cause, alternatives,
compensating controls, residual risk, rollback and live exact-unit validation.
Dedicated users/modes, empty capabilities and compatible network/syscall controls
are candidates for that review, not permission to deploy a weaker unit.

Keep ordinary workloads off the public management bridge. Isolate hostile tests
with a separate-kernel VM, no trusted data/admin keys, no default route, no routed
egress/NAT/cross-zone access and off-at-boot policy. Same-L2 attacker/target
reachability is deliberate; sharing an ordinary-workload bridge is not east-west
isolation. Host-initiated administration does not grant guest-to-host initiation.
Filtered workload NAT must exclude private/link-local/reserved and attached public
management destinations; enabling IPv6 needs equivalent verified policy. Workload
tunnels and any DNAT are separately reviewed; never expose host management ports
as a shortcut. Withholding AAAA does not block literal IPv6 management access.

Keep actual site executors private. Their reviewed executor action/path/digest
must match a live signed proposal before remote operations, with collision checks
for files, tables, bridges and both VM/CT IDs. Image digest verification, stopped
golden attestation and no live-service clone remain independent. Historical private
scripts are not portable verified provisioners: one rollback resets forwarding
rather than restoring arbitrary prior state; negative namespace probes cover only
selected ports, not all routing/IPv6/east-west behavior; a mutable image URL may
stop matching its pin. These limits require site-specific correction/qualification,
not weakened checks or a claim that this public package implements them.

Preserve independent console/provider recovery before firewall changes and verify
allowed and denied paths from the appropriate vantages. Snapshot-mode serial boot
can test bootloader/kernel/initramfs/pool import without retaining guest writes.
Unmounting a ZFS pool is not clean export; stale private mount namespaces can
prevent safe import after Rescue. Forced import is a separately approved recovery
action, not a default fix. Socket-to-service ordering can create target cycles:
verify actual dependencies rather than broadly disabling security/startup units.
SMART PASSED alone is insufficient: use raw attributes/self-tests, alerts, physical
serials and pool errors; development-only risk acceptance is not production proof.

## Physical links, copying and notifications

Distinguish a registry area from verified physical location and present activity.
Multiple device records do not prove multiple boards; a received advertisement,
RSSI or same-room label does not prove distance, active GATT, authentication or
actuation. Validate network backhaul, proxy coverage, active BLE, account/protocol
and actual physical action separately. Use the platform's Bluetooth aggregation
rather than adding a second competing subscriber. A controlled closer-placement
test may precede firmware replacement; preserve confirmed working placement and
do not move/reprogram unrelated working devices. Household evidence stays private.

For bulk transfers, prefer approved SSH with the writer on the destination native
filesystem, not a large copy through a problematic network mount. A minimal OS
may lack rsync; an explicitly approved short-lived helper or tar-over-SSH can be
an option, not permission to install one. Keep application mmap/I/O and SMB/NFS
behavior distinct; validate actual mounts/export-before-service ordering and
memory/thread constraints rather than prescribing one global thread count.

An external notification test needs exact approved destination/body/attachments
and knowledge of any queued messages retried. Queue count alone does not bind
message identity; flushing may send unrelated mail. Verify selected queue IDs,
recipient scope, transport and real mailbox receipt. An empty queue or SMTP
accepted/sent log is not recipient receipt. Never add another recipient silently.
Private test scripts and legacy polling/queue behavior remain unmodified here.

Live compatibility, current pins, access, recovery, isolation, external sends and
physical actuation remain unqualified by these offline source tests.
