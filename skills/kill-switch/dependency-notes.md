# Dependencies and unqualified operations

Linux Python3.11+ standard library for process methods; Bash plus util-linux
(script/setsid), procps (ps/pkill), coreutils (including stty) and awk for graphical sudo.
Real graphical authentication additionally needs the approved sudo/PAM/fprintd
configuration, a desktop display and zenity. Python tests create fake sudo/GUI
commands; no real sudo, secret, hardware, shutdown or network operation is used.

Complete private dead-man installation additionally depends on its root-owned
signer/token helpers, registered hardware keys and serial policy, ykman,
NetworkManager, systemd/logind, OpenSSH/OpenSSL, optional GI/zenity/notify tooling
and a controlled target-laptop drill. These are external private dependencies,
not supplied implementations or an installation recipe. Keep dry-run enabled.

soft_secret_agent_lock uses an optional existing operator-owned secret-agentctl;
its code/integrity and actual lock proof are not supplied. Cursor executable paths
are method defaults, not support for every editor/model/agent or installation.
Grant verifier, Git wrapper, private key registry, policy and current recovery
runbook remain external. Missing authority or required dependency stops the action;
source availability does not install or widen any of them.
