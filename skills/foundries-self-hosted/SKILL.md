---
name: foundries-self-hosted
description: Plan self-hosted Foundries update-server/fiocli operations with isolated factory trust, explicit PKI/TUF, scoped registration and honest OTA evidence.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Foundries self-hosted update server

Use for a selected self-hosted fioserver/fiocli installation and its local factory
trust. SaaS `fioctl` is a different service/account; never import another factory's
PKI/TUF or credentials merely because a tool or board is reachable.

This is procedure source, not a server distribution, credential resolver, flash
wrapper, renewal job or deployed OTA suite. Site inventory, accounts, datadirs,
factory identities, build/image lines and all trust material remain private.

## First gates

- Verify exact host/factory/task and live action-bound authority. Before a
  credentialed write, check the owning incident record for any chain-of-trust
  freeze. An active freeze stops the work; do not enrol a temporary replacement
  credential or continue on the affected chain.
- Preserve the configured human-presence gate for private build-manifest/layer
  pin publication and resulting CI triggers. State the exact action and verify
  the required hardware authentication completed; chat confirmation or a cached
  unlock is not a replacement. No recovery/break-glass credential fallback.
- Keep operator UI/API and device gateway separate. The source's later device
  profile requires a factory-CA-signed leaf, not a public-CA device-plane leaf.
  Operator UI may have its own browser-trusted TLS. Earlier public-CA gateway
  experiments are not qualification of that later profile; see [reference.md](reference.md).
- Never run live `auth-init`, `tuf-init` or `pki-init`. Initialisation belongs
  only to an explicitly empty new instance or separately approved recovery.
- Do not expose a service publicly without its authentication/transport plan or
  move production boards onto evaluation PKI. Preserve short token lifetimes,
  private config cleanup and separately controlled signing keys.

## Registration and update ladder

1. Select the actual approved server/factory, running source/version and trust
   profile. Verify operator auth and gateway mTLS independently.
2. Resolve a narrowly scoped routine capability credential, not an all-account
   secret bundle. Mint only the needed token with actual expiry and protect its
   response/configuration. Current tool syntax and safe credential handling must
   be qualified before use.
3. Before reflashing, use console/network/registration/TUF diagnosis. Prefer OTA
   for an already registered compatible target. Shared bench ownership and
   source-bound build/flash authority remain independent gates.
4. Bind registration to the exact factory and device identity: `DEVICE_API`
   ending `/v1/devices` without trailing slash, `-T` token versus `-t` target tag,
   and the actual allowed `devices:create` scope. Do not copy another site's OU.
5. Upload the real architecture/HWID-compatible offline content and create the
   exact authorised rollout. Upload alone does not assign an update.
6. Validate selected device check-in, tag-level TUF metadata, signed content and
   actual fetch/install/reboot/rollback requirements. Dummy/TUF/fetch smoke is
   not a completed production OTA or physical recovery proof.

Keep credentials, factory enrolment, build publication, flash/erase, public
exposure, deployment and recovery separately scoped. Nothing in this package
performs or grants those operations. Detailed methods: [reference.md](reference.md).
