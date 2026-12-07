---
name: nixos-agent-host
description: >-
  Builds and validates NixOS hosts for Codex and autonomous agents. Use for
  NixOS workstations, runners, sandboxing, or migration pilots.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# NixOS agent host

**Need-band:** Safety → Freedom — reproducible agents without risking the
primary workstation.

Project environments belong to
[`nix-devshell`](https://github.com/agent-skills-exchange/agent-engineering-workflows/blob/main/skills/nix-devshell/SKILL.md). This skill owns the OS, runtime
boundary, state, recovery, and migration decision.

Detailed gates: [reference.md](reference.md).

## Default adoption path

1. Use Nix dev shells on the existing OS.
2. Prove a dedicated NixOS VM or runner.
3. Operate a real agent workload and recovery drill.
4. Consider the primary workstation only after CLI, desktop, hardware, and
   rollback gates pass.

Do not fold all four stages into one migration.

## Host design

- Pin nixpkgs and commit the host `flake.lock`.
- Declare Codex CLI, `bubblewrap`, Git, `ripgrep`, certificates, and the small
  host diagnostic toolset. Keep project SDKs in project flakes.
- Preserve Codex sandbox and approval controls. Nix build isolation does not
  sandbox arbitrary agent commands.
- Keep agent worktrees, logs, caches, and CI work directories on durable disk.
  Treat `/run` as tmpfs unless current configuration proves otherwise.
- Bound garbage collection: protect active generations and required store
  paths; measure space before and after automation.
- Keep credentials and mutable login state outside the Nix store. Inject them
  at runtime with narrow ownership and permissions.
- Separate persistent state from rebuildable configuration and document both.

## Verification

1. Build the configuration without switching the host.
2. Run its configured VM/test path when available.
3. Deploy only to the named pilot; verify boot and remote recovery access.
4. Verify `codex`, `bwrap`, Git, project `nix develop`, and `nix flake check`.
5. Run a bounded Codex sandbox probe in a disposable workspace: allowed writes
   succeed and out-of-bound writes/network follow the configured policy.
6. Prove cold and warm workloads; inspect cache and `/run` consumption.
7. Exercise a rollback/recovery drill on the pilot.
8. For a workstation, separately prove desktop app, authentication, browser,
   audio, GPU, display, USB/debug probes, and suspend/resume requirements.

## Non-negotiables

- Do not migrate the primary workstation to solve a project-environment issue.
- Do not weaken user namespaces, sandboxing, or permissions globally just to
  silence a Codex warning; diagnose `bubblewrap` and the host policy first.
- Do not claim desktop support from successful CLI execution.
- Do not put secrets in Nix expressions, derivations, build logs, or the store.
- Do not deploy an unbuilt or unreviewed host configuration.

## Related

`nix-devshell` · `agent-runtime-security` · `host-access` · `ops-security`
