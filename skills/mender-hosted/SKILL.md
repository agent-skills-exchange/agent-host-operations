---
name: mender-hosted
description: Plan Hosted Mender MCU/Zephyr OTA with separate tenant/PAT roles, exact artifact/device identity, pinned clients and data-preserving updater storage.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Hosted Mender MCU / Zephyr

Use for the workstation/device workflow with mender-mcu, MCUboot and zephyr-image.
Select the actual approved server/region and account; `https://hosted.mender.io`
is the original US example, not authority to use a tenant. Project build/flash
configuration, groups, consumer pins and provider accounts remain private.

## Credentials and proof boundaries

- The tenant token belongs to device configuration/image; the PAT belongs to
  authorised workstation CLI/REST management. Never substitute one for the other
  or put a management PAT into firmware. Optional login email/org metadata does
  not grant account authority.
- Keep canonical values in the approved scoped secret provider. New/rotated
  secrets use trusted capture, not chat, tracked files or tool output.
- A gitignored local configuration is ephemeral build material, not the secret
  source of truth. It can still leak through build outputs; keep credential-
  bearing images, logs and snapshots private and dispose only under actual scope.
- Demo MCUboot signing material is lab-only. `native_sim` is simulator proof,
  not EVK/FRDM hardware acceptance. Real field OTA needs dual-slot operation,
  explicit confirm/rollback and recovery evidence, not download-and-hope.

## End-to-end sequence

1. Freeze the reviewed client/source/configuration and compatible board layout.
   Follow [persistent storage compatibility](reference.md#persistent-storage-compatibility)
   before changing flash, NVS, CRC or updater state.
2. Materialise only the approved tenant token into the private local build
   fragment, select the real server, then sysbuild with explicit artifact name.
   Token rotation requires rematerialising and rebuilding/reprovisioning under
   the applicable credential/device scope; no stale-image assumption.
3. Verify device_type, source/build hashes, signing policy and exact board/probe.
   Flash only within device authority using the project's reviewed exact-range
   method. Mass erase is not a routine enrollment or updater recovery action.
4. Prove device networking/TLS and identity; inspect the exact pending device.
   Accept only that device/auth set under provider authority, using a PAT.
5. Upload the reviewed `.mender` artifact, select the exact device/group/type
   target and deployment limits, then verify actual device download, reboot,
   artifact change and confirmation/rollback. Upload or a server success status
   alone is not device or field-recovery acceptance.

Keep credential resolution, build, acceptance, deployment, flash and destructive
recovery separately scoped. No live operation is performed by this package.
See [reference.md](reference.md) for endpoints, tool limits and evidence gates.
