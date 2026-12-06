# Private access record checklist

Maintain a dated operator-owned record of VM UUID/configuration, current power
state, actual host/guest/SSH versions, network route, trusted-console-confirmed
host key, known-hosts/identity references, authenticated user and process token,
commands/results and limitations. Do not copy private keys, credentials, TPM state
or recovery secrets. A similarly named remote VM is a different target.

Console loopback keyscan can obtain the running server's public key when the
public-key file is inaccessible; preserve its ACLs and independently compare
the candidate network key. Use a short private task-scoped control path and
known-hosts file. A working default configured identity does not require agent
key enumeration or prove which identity was accepted; record that uncertainty.

An elevated SSH token can coexist with an unelevated desktop token. Check the
actual process; do not provision new admin access or relax UAC to fix a privilege
problem that is absent. A post-quantum negotiation warning is not permission to
change algorithm policy or claim post-quantum protection.

For storage, record actual parent/child attachment chain, capacities, snapshot
and private byte-verified preservation. Copies predating new guest writes are
historical evidence, not a safe blind rollback. Record recovery partition/image
location/hash, encryption status and exactly which integrity checks ran. A clean
dirty bit is not a full surface scan; access success is not a storage acceptance.

For native builds, GUI or USB/IP, retain exact source/executable/DLL identity,
real-versus-fixture distinction, tool versions, authenticated execution context,
physical adapter/import path and test windows. Keep failed attempts. Targeted
case successes do not replace a failed aggregate run; a short live capture does
not prove controller queries, long reliability or untested chooser interactions.

Record temporary route/session expiry, automatic handback and whether persistence
actually exists. Re-resolve VHCI and VirtualBox USB identifiers after reconnect.
An empty Windows usbip port list can be correct when the host imports the device
and passes it through to the guest's vendor driver. No record here provides a
live endpoint, credential, device ownership or completed operational test.
