# Hosted Mender procedure and limits

## Secret roles and ephemeral materialisation

Keep tenant token, PAT, optional login identity and organisation metadata in
separate operator-owned references. Resolve only the needed item through the
existing least-privilege provider. No private BWS project, key names, token file,
account email, organisation ID or resolver implementation is supplied here.

For the actual mender-mcu integration, generate a private gitignored
`mender-local.conf` containing the approved tenant and server selection only at
build time. The historical US configuration used `CONFIG_MENDER_SERVER_HOST_US=y`.
A PAT-local fragment existed for legacy scripts but must not be put into device
firmware; prefer a separately authorised management credential route. Rotation
of a baked-in tenant token requires rematerialisation and a rebuilt image, not
just changing workstation environment state.

Never expose real credentials through shell tracing, process argv, logs, chat,
captured environments or public artifacts. `curl -H "Authorization: Bearer ..."`
and `mender-cli --token-value ...` put expanded values in argv even if nothing is
echoed. Use the actual tool's supported protected credential route, or an approved
restricted configuration/stdin handoff. No new resolver or credential automation
is implemented by these examples. Validate the installed CLI's actual options.

## Tool/version and project boundaries

The source used mender-cli2.0.0, mender-artifact, curl/jq and a Zephyr/west
mender-mcu checkout. These are historical source observations, not a current
installation or platform compatibility recommendation. CLI2.0.0 lacked a groups
subcommand; use the supported REST operation when the installed CLI lacks it.
Do not silently replace the documented CLI with an unrelated older version.

The source used project-local tool binaries and a Go/libssl development toolchain
to build its selected CLI. Verify the real upstream release/source, signature,
dependency closure, licence and current supported version before installation.
No CLI/client body or toolchain is vendored here.

Project-owned scripts for enrollment, deployments, flashing and pin updates
remain with their projects. This package supplies methods and API shapes, not
fictional implementations of those scripts or a preconfigured tenant/group.

## Board, artifact and identity

Examples of upstream Zephyr board selectors include
`mimxrt1180_evk/mimxrt1189/cm33`, `frdm_imxrt1186/mimxrt1186/cm33` and
`native_sim/native/64`. Their device_type strings must match the generated
artifact and the actual project's client configuration. Verify exact board
support for the selected pinned source; do not infer physical support from sim.

The original inventory identity was `soc_uid`: uppercase hexadecimal without
separators from Zephyr hwinfo. A SoC UID is an identifier, not a credential.
Changing identity schema, for example MAC to soc_uid, creates a new pending
device; reconcile records under explicit scope instead of accepting every entry.

Keep simulator, physical lab and field groups distinct. Use the approved project's
actual group, not a historical lab alias. Group targeting affects multiple
devices; explicit device UUID targeting is appropriate for a bounded one-off.
Filter and verify group/device_type/identity before any deployment.

## Management API shapes

Use the approved server and protected PAT handling; these paths describe API
semantics, not executable authenticated requests or permission to operate them.

| Action | Method and path | Binding |
|---|---|---|
| Inspect pending | GET `/api/management/v2/devauth/devices?status=pending` | Selected tenant and minimum device metadata |
| Accept auth set | PUT `/api/management/v2/devauth/devices/{device_id}/auth/{auth_set_id}/status` | Exact verified device/auth-set; body status accepted |
| Set static group | PUT `/api/management/v1/inventory/devices/{device_id}/group` | Exact device and approved group |
| Group deployment | POST `/api/management/v1/deployments/deployments/group/{group}` | Approved artifact/name, group membership and force_installation false unless separately reviewed |

The UI equivalent for acceptance is Devices → Pending → Accept. Artifact upload
uses the installed tool's supported artifacts-upload command and the exact
reviewed `.mender` file. Validate HTTP/CLI outcome without printing credentials;
an HTTP response alone is not hardware or rollback evidence. Review current API
compatibility rather than assuming these historical endpoints are permanent.

## Build and flash sequence

Use the actual project and selected CM33 board, a clean named build directory,
`west build -p --sysbuild`, its private `EXTRA_CONF_FILE` and explicit
`CONFIG_MENDER_ARTIFACT_NAME`. FRDM networking/DSA fragments come from the pinned
project board configuration, not a universal copied command line.

Historical lab flashing erased, loaded a signed slot image without reset, then
loaded MCUboot with reset. That order is not a safe recovery default: erase can
destroy updater keys and persistent state. Bind slot addresses and erase ranges
to the actual built partition map; never copy a project's literal offset as a
portable value. Prefer separately reviewed exact-range writes after preservation.

Observe actual DHCP/TLS, pending identity, device acceptance, artifact availability,
download, reboot, new artifact and confirmation/rollback. Separate lab direct flash
from field OTA, and keep simulator/physical evidence distinct.

## Shared-client pin and consumer policy

Select one reviewed client/fork and full source SHA, recorded in a machine-readable
project pin. A branch label or tag alone is not an immutable source identity.
Reconcile all affected consumer manifests together; use their existing reviewed
pin-bump and drift-check tools. A pin bump is not complete until the actual
project-defined smoke matrix passes on the required proof classes. Do not claim
every consumer changed from one manifest edit or simulator-only test.

Private fork/branch names, product consumer lists and site scripts remain private.
Their generic ownership, drift and cross-consumer validation policy is retained.
Upstream issues being unavailable is not permission to post elsewhere as the
user; prepare a private support note under the actual communication scope.

## Bounded failure triage

| Symptom | Evidence and correction boundary |
|---|---|
| Secret resolution fails | Check provider/metadata/permission route without revealing values; missing metadata is not necessarily a missing credential |
| Device never pending | Exact networking/TLS, tenant selection and bounded serial evidence |
| Device401 | Stale/wrong tenant or server; verify before a separately authorised rotation and rebuilt image |
| CLI401 | PAT/tenant role, expiry, server and account; no blind token retries |
| Rejected deployment | Artifact name, device_type, target group/device and client compatibility |

## Persistent storage compatibility

Inspect the pinned client implementation and actual built `.config`/DTS, not
only intended configuration fragments. `CONFIG_MENDER_STORAGE_DEPLOYMENT_DATA_CRC`
protects its deployment-data payload; it is not `CONFIG_NVS_DATA_CRC` for every
NVS record. Enabling NVS data CRC over a previously non-CRC store can make records
incompatible unless a data-preserving migration is proven.

Derive NVS and deployment-log ranges from actual partition, sector offset/count
and measured erase geometry. Preserve updater private/public keys, identity,
provides, artifact name and deployment state/logs. Do not mount another independent
NVS handle over the same range or choose shared keys without ownership review.
An apparently unused tail is not proof that physical flash is empty or unowned.

Prefer separately owned erase-aligned application storage with its own integrity
format when that avoids updater incompatibility. Prove power-loss commit/readback,
generation exhaustion and recovery. Provision missing state explicitly; never
silently reseed it. CRC detects corruption, not authenticity or malicious rollback.

Before deployment freeze actual layout/config/source/binary evidence, make a
private same-device recoverable snapshot, prove compatibility/preservation and
verify exact-range writes. Credential-bearing flash/images stay private. Mass
erase is not routine updater recovery. Existing exposure/restoration deadlines
remain binding; a source edit does not extend them.

A layout planner proves arithmetic/non-overlap only, not physical ownership,
deployed epoch backend, hardware preservation or erase authority. Recompute for
each candidate from actual product partitions, client storage source and built
configuration; never copy another product's offsets as universal defaults.
