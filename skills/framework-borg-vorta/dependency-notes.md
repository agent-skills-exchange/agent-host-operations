# Backup dependencies and limits

The source described Vorta0.8/Borg1.2, not qualified current releases or Borg2.
Verify actual versions and SQLite schema. Reading guidance requires no tools;
operational tools are conditional and must be preflighted for the selected step.
No package, hook, profile, SSH alias, keyring entry or repository is installed.

Borg/Vorta, OpenSSH and the approved secret/keyring backend provide the real
backup path. sqlite3 is for bounded read-only metadata; iproute2/NetworkManager
and systemd journal/power evidence are conditional Linux diagnostics. Sleep
inhibit scripts and actual routes/profile configuration remain operator-owned.

Private source paths, archive/repository identity, schedules, key/passphrase,
retention, excludes and restore assets are not public defaults. Version/database
and documentation tests do not prove archive integrity, a usable independent
backup, current scheduling or restore success. No runtime network permission,
backup start, prune, repair or restore is granted by installation.
