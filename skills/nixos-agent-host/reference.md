# NixOS agent host — rollout and evidence

Dispatcher: [SKILL.md](SKILL.md).

## Stage gates

| Stage | Required evidence before advancing |
|---|---|
| Nix on existing OS | Pinned project flake, clean-shell build/tests, no secrets in store |
| NixOS VM/runner | Configuration builds, VM/test passes where available, Codex sandbox probe passes |
| Dedicated host | Boot and recovery access, rollback drill, durable work/caches, cold and warm workload evidence |
| Primary workstation | Dedicated-host evidence plus desktop, auth, browser, audio, GPU, display, USB/debug, suspend/resume proof |

The default decision after any failed gate is to keep the current workstation
and repair the pilot. A project flake may still be adopted independently.

## Configuration ownership

Keep these layers separate:

| Layer | Owns |
|---|---|
| Host flake/NixOS module | Kernel, services, users, host tools, `bubblewrap`, storage, recovery |
| Codex configuration | Runtime sandbox, approvals, writable roots, network policy |
| Project flake | Compiler, SDK, formatter, tests, runtime libraries |
| Runtime secret provider | API credentials, OAuth/login state, signing and SSH material |
| Persistent state map | Worktrees, task state, caches, logs, databases |

This separation lets an agent change a project toolchain without widening the
host boundary or rebuilding unrelated services.

## Pre-deploy review

- Exact target host and current recovery route are known.
- Prove at least two independent access paths (for example direct SSH and an
  out-of-band console). A documented path that rejects authentication is not
  recovery evidence.
- `nixos-rebuild build --flake .#HOST` succeeds.
- The diff is reviewed, especially users, SSH, firewall, filesystems, mounts,
  bootloader, sandbox/user-namespace settings, and garbage collection.
- Stateful paths and free-space requirements are recorded.
- The runner is idle by workload evidence, not merely because its listener
  service is active; check for an active worker/job immediately before change.
- The previous bootable generation remains available, and a current snapshot
  or equivalent recovery point is confirmed to exist rather than inferred
  from a backup policy.
- The deployment does not depend on an interactive secret entering the store.
- When the candidate crosses kernel, systemd, or udev releases, compare the
  cold-boot interface names and assert the supported and rollback variants
  separately. A successful live activation preserves the already-named NIC
  and does not prove that the next boot will configure networking.
- If the service owns more than one durable state/work directory, avoid an
  unproven `DynamicUser` layout. Prefer a declared system user/group with
  narrow directory modes, then verify ownership after a service restart and a
  cold boot.

## Codex sandbox probe

Use a disposable repository and the intended Codex permissions profile. Check
only the boundaries the host is meant to enforce:

1. Read and write inside the disposable workspace.
2. Attempt a write outside configured writable roots; it must be blocked or
   enter the expected approval path.
3. Exercise one network request under the intended network policy.
4. Confirm spawned tools inherit the same boundary.
5. Remove the disposable workspace through the normal recoverable workflow.

Nix sandbox success is not evidence for this test. The probe must execute
through Codex's runtime boundary.

## Secrets and store check

- Search evaluated/build outputs for known secret filenames and placeholders,
  never for the secret values themselves.
- Inspect ownership and mode of runtime credential files.
- Keep OAuth/login caches in declared persistent state, outside derivations.
- Treat logs and crash dumps as potential secret-bearing state.

## Operations

- Keep CI work folders and growing caches off `/run`.
- Key durable caches by lock/dependency hash, tool version, and architecture.
- Measure Nix store growth; use bounded, reviewed garbage-collection policy.
- Verify both the normal update and rollback paths after material host changes.
- Cross-release live activation can replace the system message-bus
  implementation and strand the activation helper or logind. Keep an
  independent guest-agent/console path; after a successful test activation,
  prefer `nixos-rebuild boot` plus a controlled pilot reboot for the
  rollback/forward boot proof when live handover is unreliable.
- Prefer another pilot/VM generation over mutating the known-good host in place.

## Workstation decision record

Record pass/fail evidence for CLI and desktop separately. A working Codex CLI,
IDE terminal, or remote agent does not demonstrate that the desktop app and its
browser/computer-use integrations work on NixOS. Keep Ubuntu as the known-good
workstation until every required daily workflow has current evidence.

For a foreign Electron package, keep compatibility shims in a disposable VM
variant until they are proven. Check the frontend executable and any embedded
CLI separately. With `nix-ld`, add packages for the ELF dependencies; note that
modern nixpkgs exposes GBM as `libgbm`, while `libglvnd` supplies `libGL.so.1`.
A bounded Xvfb launch without `--no-sandbox` can prove loader, Chromium sandbox,
and headless startup behaviour. It does not prove real GPU/display, login,
browser/computer-use, audio, updater, user-state, or suspend/resume workflows.
