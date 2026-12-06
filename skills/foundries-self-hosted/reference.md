# Self-hosted update-server evidence and limits

## Installation and trust boundaries

Record actual server/CLI source/version, binary/service, private datadir and
backup/restore evidence. Datadir includes auth, certificates, TUF signing roles,
database, device evaluation identities and update content. Never clone a live
datadir into a new factory: use a new instance, datadir, OU, credential scope,
PKI/TUF set and private subscriber binding. Copy methods, not trust identities.

Historical installation used a CGO Go build and separate server/operator CLI.
Rebuilding a binary does not require reinitialising existing PKI/TUF/auth. A
short service restart or UI status code is not full OTA/recovery acceptance.
Actual build, publishing, renewal and restore automation stays project-owned.

## UI login, tokens and transport

The historical local auth used `fioserver-session`/`fioserver-csrf`, HttpOnly,
Secure and SameSite=Strict. A browser will not send Secure cookies on plain HTTP.
That failure is not permission to remove cookie security. Use an approved TLS
or local protected tunnel route; manual HTTP/API handling requires its own
qualified isolated transport, never unreviewed public plaintext credentials.

Protocol sequence, not a credential-bearing command recipe:

1. Request the login-rendering `/devices` page as HTML; retain CSRF only in the
   approved secret-handling context, not chat/evidence logs.
2. POST `/auth/login` with the actual username/password/CSRF and matching cookie
   and X-CSRF-Token. Preserve same-session protection.
3. Capture the resulting session securely; later requests need appropriate
   cookies and CSRF. Cookie/session success is not a grant to operate a factory.
4. POST `/users/{url_encoded_username}/tokens` for the authorised exact user,
   scopes and RFC3339 expiry. A201 body is the raw secret token, not public output.

The source token scopes included `devices:create`, `devices:read`,
`devices:read-update`, `updates:read` and `updates:read-update`. Choose only needed
scopes from the actual installed API. Historical `devices:write` was invalid.
Usernames may be email addresses; do not assume an old bare login is still active.

Historical `fiocli login` required a token argument, not interactive password
login. Expanded argv, shell traces and cached config can expose that credential.
Use a supported protected route or separately qualified operator integration; if
the installed CLI only permits unsafe handling under the current policy, stop.
Do not invent a stdin option, new resolver or alternate identity to proceed.

For429, respect the actual server unblock timestamp with an authorised event/timer
or later user-requested retry. Do not loop token mint/upload requests, poll with
the model or retry an unchanged failure. Reuse an approved short operator session.

## Device gateway TLS and loader caveat

Keep operator UI/API and mTLS device gateway endpoints/ports explicit. A device
gateway is not a browser website;403 after a valid TLS handshake without a client
certificate can establish reachability, not device auth or complete PKI safety.

Distinguish server identity/trust from factory-signed client identity. Earlier
source experiments used a public-CA server leaf with system CA trust and a factory
client certificate. The later dispatcher explicitly required factory-CA leaf-only
TLS on the device plane because compose-proxy/DeviceCa behavior differed. Preserve
that later selected profile; the earlier smoke record is not a portable supported
alternative. This migration did not reconcile or qualify the live implementation.

Inspect the actual client trust settings, signing chain and server loader before
deployment. The documented `LoadDeviceCa` path needs `device-ca.key`,
`device-ca.crt` and `root.crt`; a multi-PEM TLS fullchain was rejected by the
historical loader. Dropping those files onto a mismatched public-CA datadir can
prevent startup. Preserve the supported leaf/fullchain representation, separate
UI/device certificate roles and approved renewal/rollback method. Do not run
live pki-init as a certificate fix or replace one CA with another by assumption.

Verify certificates with the intended trust roots using existing OpenSSL tooling
without printing private keys. DNS/mTLS routing and any hairpin/resolve override
must preserve hostname verification. A DNS-only route or bypassing a web proxy
does not itself establish source access control or grant a DNS write.

## Device registration and TUF publication

`DEVICE_API` points to the exact factory's `/v1/devices`, without trailing slash.
`lmp-device-register -f` selects its actual OU; token is `-T`, target tag `-t`.
An invalid/stale token, wrong host or OAuth path is not a reason to reflash.
Device label updates use the actual API's `/v1/devices/{uuid}/labels` shape and
separate write authority; no site group names are supplied here.

Device check-in `/device` may update last_seen; it is not necessarily read-only.
`/config` can return204. TUF requests need the correct `x-ats-tags`/client tags,
an assigned rollout and tag-level metadata:

- `updates/{tag}/tuf/1.root.json`
- the corresponding timestamp, snapshot and targets roles

Per-update `updates/{tag}/{name}/tuf/` alone was insufficient for the historical
client's initial trust. Missing tag metadata or rollout can cause root404. Repair
the reviewed publication path, preserving valid signatures/roles/expiry, rather
than blindly copying role files, changing trust or reflashing a healthy client.
All four `/repo` role responses plus selected device/update identity form a TUF
smoke gate, not evidence that firmware or an application was installed.

## Offline update and compose-app proof

The historical upload format needed `apps/` and/or `ostree_repo/`; apps-only
updates needed the real hardware ID. Where the server signs TUF, reconcile any
bundled TUF with that supported signing mode under the actual project policy.
No dummy key/hash or unverified metadata replacement proves signed content.

For compose content, use reviewed immutable image digests and explicit target
architecture when pulling with composectl. A host-architecture default can omit
arm64 layers. The offline layout needs actual `apps/apps` and `apps/blobs`, not
just a named fake hash. An app-only update may need the actual running OSTree
commit so a client does not request absent OS content.

Upload, then create the exact rollout to the selected UUIDs; verify the device's
assigned update, TUF, real blob fetch and required subsequent installation stages.
Historical fioup>=1.4 supported compose proxy rewriting via `/app-proxy-url`;
an older aklite binary did not necessarily implement COMPOSE_APPS_PROXY. A token-
bearing registry URL must stay out of public evidence. Check actual versions and
client capabilities rather than claiming fetch support from TUF-check success.

Before any temporary client switch, privately preserve the exact local state
(including certificates, config and database), stop only owned clients under
scope, bind the selected factory root and plan restoration. Masking existing
image trust roots, installing a composectl wrapper or bind-mounting over a vendor
binary are real trust/configuration changes, not generic smoke-test setup. The
site's wrapper/service is not provided here; prefer a reviewed image-line fix.
Do not start a daemon capable of installing updates during fetch-only work.

## A second device identity

Use a separate private output directory and unique approved device identity for
any additional certificate. Never overwrite an existing evaluation identity or
invoke a stock script against a live datadir without inspecting its path/name
assumptions. Historical scripts expected older device-ca file names. Follow the
actual reviewed key/CSR/signing/OU flow and keep private keys private. Assign the
exact new device's update before interpreting TUF failure as credential failure.

## Yocto image/build methods

Keep the build on its authorised runner, not an underpowered board. Preserve
valid in-tree build/layer resolution; relocating TMPDIR is different from
symlinking the whole build directory and breaking BBLAYERS.

Review actual local/auto config before a build: applicable sstate mirrors,
thread/parallel-make counts, ccache/hash service, required vendor licence acceptance
and reviewed source mirrors. The old site disabled an unsuitable remote sstate
mirror; that is not a portable instruction to disable useful caches or checks.

Do not edit local.conf/auto.conf while BitBake runs: task basehashes can become
nondeterministic. Stop only the owned job under actual scope, apply a reviewed
change and restart in a fresh noninteractive environment with explicit machine,
distro and build directory. Do not kill unrelated jobs or wipe work/stamps as a
diagnostic shortcut; cleanup is separately scoped. Avoid intrusive environment
dumps or stacked guest-exec wrappers on a saturated host. Follow one bounded
job/log through supported completion evidence, not autonomous polling.

Package reproducibility flags/SOURCE_DATE_EPOCH do not prove OSTree/WIC/OTA images
bit-identical. Compare actual clean-build deploy hashes under the required matrix.
A flash package can need uuu, WIC, bootloader/SPL and additional boot files; WIC
alone or a programming-USB enumeration is not proof of a bootable result. Keep
console UART separate from OTG, verify image/probe/boot storage and exact erase
scope, and diagnose Wi-Fi after console before declaring a reflash necessary.
Manufacturing-tool variants can enumerate different USB product IDs; reconcile
the actual ROM/tool/image combination rather than blindly reuse an older helper.
Avoid nested credential-bearing sudo/SSH heredocs. Use the existing trusted
privilege route and inspected bounded command transport, not echoed passwords.

## Restore and acceptance

Prefer the actual verified guest/data backup. Restore key/auth/TUF/database state
coherently, verify protected offline key backups without exposing values, then
validate operator auth, selected known-device mTLS, tag TUF and actual OTA stages.
A hostname-only change does not justify regenerating factory/auth/TUF trust.
Keep init commands confined to explicitly empty instances or approved disaster
recovery; live `auth-init`, `tuf-init`, `pki-init` remain prohibited defaults.

Retain stage-specific proof: UI auth, token scope/expiry, selected device check-in,
real upload plus rollout, metadata, fetch, install/reboot and required rollback.
Dummy-content/TUF smoke, laptop fetch and simulator tests do not become physical
board or field acceptance. Public service availability does not prove private
backup/restore, renewal, hardware presence or a safe fleet rollout.
