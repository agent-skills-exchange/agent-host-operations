# Helper, dependency and qualification limits

The retained `scripts/windows-ps-stdin.sh` requires Bash, realpath/cat (coreutils),
OpenSSH and a separately verified Windows OpenSSH/Windows PowerShell endpoint.
Invoke explicitly with bash, an already-authorised SSH target, readable
known-hosts file and non-secret script. It has no default target, credential or
workspace and does not verify grants or independently authenticate a host key.

The helper rejects leading-option/invalid target syntax, missing inputs and
whitespace in the resolved known-hosts path. It sends one guarded scriptblock
with terminating-error preference and a catch returning nonzero, retains strict
host-key/batch/identity checks and propagates the SSH process's failure.

Limits: connection/liveness timers are not an overall command deadline; apply an
approved bounded supervisor. Existing SSH config can reuse a master, so a grant
requiring a fresh key check needs an independently configured non-reusing route.
The helper has no output cap, script-content/secret filter, target-to-VM identity
verifier, remote lock or process-tree cleanup. It relies on caller preflight,
trusted inputs and bounded evidence handling. Do not send secrets through it.

PowerShell native executable failures do not necessarily throw under Windows
PowerShell; the supplied script must check `$LASTEXITCODE` and its own assertions.
An explicit `exit`, nonterminating native failure or spawned background process
can escape the intended assertion model. Offline payload/transport tests do not
prove real PowerShell execution or remote cleanup; qualify them on the actual
authorised target before operational use. Never use execution-policy bypass.

VirtualBox, guest metadata/console, native compiler/SDK, vendor DLL/driver,
USB/IP and PCAN hardware are conditional dependencies of the selected procedure,
not packages installed or platform support proved here. Keep identity records,
credentials, access routes, disk images and device ownership private. No VM,
storage, driver, privileged task or hardware operation occurs during source tests.
