---
name: windows-vm-access
description: Access an existing Windows development VM from Linux using verified VM identity, console-verified SSH host keys and reusable SSH connections. Use for VirtualBox Windows access, SSH readiness and guest command execution; not general VM provisioning or driver installation.
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Windows VM access

Optional, task-loaded guidance. Loading this skill grants no authority and does
not make it part of Briar's always-loaded core.

## Related owners

- [Preferred tools](https://github.com/agent-skills-exchange/agent-tool-selection/blob/main/skills/preferred-tools/SKILL.md): tool selection and domain catalog. Keep VM access procedures here, not in its core.
- [Ops security](../ops-security/SKILL.md): live authority, existing grants, credentials and security-posture changes. Read for consequential VM/access changes.
- [Agent collaboration](https://github.com/agent-skills-exchange/agent-working-practices/blob/main/skills/agent-collaboration/SKILL.md): recovery and task boundaries, only when those operations apply.
- [USB hardware tracing](https://github.com/agent-skills-exchange/agent-engineering-workflows/blob/main/skills/usb-hardware-tracing/SKILL.md): use separately when USB tracing is requested. VM access does not authorise adapter takeover or driver installation.

Follow the operator's applicable evidence limits. Keep observations bounded;
reuse unchanged source-bound evidence and never poll without monitoring scope.

Keep a dated resource record using [the record checklist](references/access-record.md).
Private target addresses, identities, prior results and credentials are not
included in this package and are not live authority.

## Access workflow

1. Establish the principal's requested VM/task and executing subject. Inspect existing
   signed coverage before proposing changes. A source chat's grant, a reachable
   SSH endpoint or an existing logged-in session is not execution authority.
2. Locate an existing VM, bind its UUID and configuration path, and inspect
   power state, configured memory, disk/snapshot chain and networking. Reuse it;
   never create, reset, replace disks or alter networking merely to gain access.
3. Start only under verified coverage. Validate launch once: VM running plus
   fresh guest startup evidence or visible Windows screen. Cached Guest
   Additions properties alone are not proof Windows booted this time.
4. Obtain guest IPv4 and username from current Guest Additions metadata or
   console. Treat these as route candidates; bind the endpoint to the VM using
   an independently verified SSH host key before authentication.
5. Inspect an existing SSH alias's resolved hostname, user, proxy and identity
   references. A similarly named remote Windows machine is a different target.
   Do not dump keys, agent identities, secrets or unrelated configuration.
6. Check TCP/22 once with a short connection/read deadline. A Windows OpenSSH
   banner proves a listener, not trusted identity or successful login.
7. If the host key is unpinned, use the trusted VM console to show its public
   key/fingerprint. Preserve key-file ACLs. When a public-key file cannot be
   read, a console-run loopback `ssh-keyscan -t ed25519 localhost` can obtain
   the running server's public key without reading private keys or changing ACLs.
   A keyscan over the untrusted LAN alone is not verification.
8. Compare the console key to the candidate network key. Pin the verified key
   under applicable signed coverage, preferably in a task-scoped known-hosts
   file. Record VM UUID, address, hostname and fingerprint, not credentials.
9. Authenticate with an already approved resource-specific identity, using
   `BatchMode=yes`, `StrictHostKeyChecking=yes` and a bounded connect timeout.
   Stop on authentication failure; do not guess passwords, try unrelated keys
   or enable password login. A Windows Hello PIN is not an SSH password.
10. Reuse one SSH multiplexed connection for related commands. Use a short,
    private control-socket path; long project paths can exceed Unix socket
    limits. Do not solve this by disabling host verification or credential gates.
11. Validate the authenticated guest with bounded `whoami`, `hostname` and OS
    version output. Record access as working only after actual command success.

## Console and command handling

- the principal enters Windows login credentials directly in the VM. Never ask for a
  PIN/password in chat, capture it, retrieve it or bypass the lock screen.
- GUI keystrokes require the intended guest window and visible execution
  context. Do not send text to a password prompt or unknown active application.
- VirtualBox keyboard text injection can mismatch US/UK punctuation, corrupting
  quotes and backslashes. For non-secret PowerShell commands, UTF-16LE
  `-EncodedCommand` avoids those quoting failures; encoding is not encryption.
  Inspect the original command and verify the visible result. Never encode
  secrets for transport through logs or tool arguments.
- Windows OpenSSH's default cmd shell can reject encoded command lines above
  roughly 8191 characters. For long non-secret scripts use a single guarded
  PowerShell scriptblock over stdin, with an outer catch returning failure;
  test that a failed assertion prevents later statements. Do not stream separate
  destructive statements or bypass execution policy. Preserve SSH host checks.
- Prefer SSH after access is verified. State whether the guest shell is cmd,
  Windows PowerShell or PowerShell 7; use explicit shell invocation when needed.
  Do not copy Linux shell syntax into Windows commands blindly.
- Preserve UAC, Secure Boot, driver signing, firewall and key ACLs. An access
  failure is not permission to relax any of them. Escalation or authentication
  setup requires exact scope, normal approval and least-privilege review.
- A queued application request is not an open/usable console. Do not create
  competing terminals or leave secret-entry processes waiting.

## Native Windows GUI, build and USB/IP tests

For native builds, offline GUI checks, interactive-session execution or PCAN
transport validation, load [native Windows GUI](references/native-windows-gui.md)
only for that phase. Successful attachment, fixture rendering and a warning-only
adapter check do not establish live hardware acceptance. Existing grants and
exclusive device ownership remain mandatory; this procedure grants neither.

## Storage-related access failures

If a VM loses both SSH and keyboard response, inspect its power state and host
storage log before treating this as authentication or elevation failure. For
approved VirtualBox disk-chain or Windows recovery-partition work, read the
optional [storage procedure](references/virtualbox-storage.md) only for that phase.
It grants no disk operation, security change or device ownership.

## Administrator access

Check the actual SSH token before attempting elevation. A user's group
membership, desktop login and an SSH session can have different effective
privileges. This read-only PowerShell check tests the current process token:

```powershell
$identity = [Security.Principal.WindowsIdentity]::GetCurrent()
$principal = New-Object Security.Principal.WindowsPrincipal($identity)
$principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
whoami /groups
```

An administrator result plus enabled Administrators membership and High
integrity establishes that this SSH process is already elevated. Do not add
another account, alter SSH authentication, disable UAC or ask for credentials
to solve a privilege problem that is absent. Use the existing session only for
operations covered by live authority; an administrator token is capability,
not the principal's permission.

If the token is not elevated, first determine whether the existing account is
an administrator with a filtered token or a standard user. For an authorised
interactive task, use the normal visible desktop UAC route, such as
`Start-Process powershell.exe -Verb RunAs`, with the principal approving the prompt or
entering credentials directly in Windows. Do not assume this works from a
headless SSH session or that a GUI launched there appears on the principal's desktop.
No UAC bypass, scheduled-task/service workaround, administrator-group change,
`LocalAccountTokenFilterPolicy` edit or remote-UAC relaxation is implied.
New access provisioning or security-posture changes require separate scope.

Prefer noninteractive supported installer commands for authorised SSH admin
work. Interactive installers may need the visible VM desktop and normal UAC.
Log the operation's result without capturing credentials or secure-desktop input.

## Handoff evidence

Record VM identity/state, fresh OS evidence, verified SSH fingerprint, approved
identity reference, authenticated user, actual command result and next blocker.
Keep public route metadata in a separate project reference, not in the generic
procedure. Do not present a listening port, successful boot, Linux execution,
Wine or cross-compilation as native Windows application acceptance.

## Failure lessons

- `ControlPath too long`: shorten the path in a private directory, then retry
  the corrected connection once; this is not an authentication failure.
- `Host key verification failed`: verify through the console; never use
  `StrictHostKeyChecking=no`, `accept-new` or delete an old key to conceal a
  mismatch. An IP change does not justify trusting a new key.
- Public-key file access denied: preserve ACLs; use trusted console loopback
  keyscan if available or ask the principal to inspect through a normal trusted admin
  session. Do not grant new file access merely to read a fingerprint.
- Typed PowerShell parse error: diagnose actual injected text/layout, correct
  command transport, and verify the result; do not blindly replay it.

## Private recovery

Read [helper/dependency limits](dependency-notes.md) before using the
[explicit-target stdin helper](scripts/windows-ps-stdin.sh). Preserve private
host records; recovery and offline tests do not establish live VM access.

Assisted-by: Briar.
