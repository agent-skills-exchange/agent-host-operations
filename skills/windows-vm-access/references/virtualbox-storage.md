# VirtualBox storage and Windows recovery

Optional, phase-scoped procedure. Load only for an approved storage operation or
storage-related access failure. Live authority and posture review remain with
ops-security; this file grants no resize, snapshot, partition or security change.

## Establish the host-side disk truth first

The following version-specific observations are inherited historical source
lessons, not storage experiments repeated or qualified during this migration.

Bind VM UUID, active attachment, every VDI parent UUID, capacities and current
snapshot. A successful leaf resize is not proof that the whole chain can read or
write the new range. On VirtualBox7.2.6, a larger differencing VDI over a smaller
parent reproduced VERR_INVALID_PARAMETER; growing the parent to the same
capacity restored merged reads. This was tested on disposable32/64MiB disks,
before any real chain repair. Do not generalise a CLI success into runtime support.

Before an unproven chain repair, validate the method on disposable same-version
disks. Explicitly review parent changes: historical snapshots also see the new
nominal capacity. Agree preservation/rollback with the principal; an existing snapshot
is not an independent copy of the current disk. Preserve and byte-verify the
original chain before repairing a failed resize. Keep sensitive opaque VM-state
copies private and local; never extract TPM state or recovery secrets.

VM-off, exact-identity, capacity and attachment checks precede offline repair.
Never automatically shrink, merge/delete snapshots, replace the attached disk,
restore an old snapshot or manually edit VDI headers. After a repair verify the
whole chain and unchanged child bytes before normal boot. Do not restore a
parent backup after subsequent guest writes without a new specific recovery plan.

## Recognise automatic pauses, not just lost SSH

Inspect VM state and the current VBox.log. BLKCACHE_IOERR and failed writes with
VERR_INVALID_PARAMETER can automatically pause the VM, making both SSH and
keyboard input appear broken. Stop guest mutations and diagnose host storage;
do not repeatedly resume, reset, force shutdown or change authentication.

An image hash read before an I/O failure may have come from guest caches. Treat
persisted filesystem assumptions as invalidated; after host repair verify actual
boot, fresh guest state and real disk activity with no recurring host I/O error.
Use event waits or actual process completion, not model polling. The installed
VBoxManage guestproperty wait accepted `--timeout 55000`, not the equals form
shown in its help; distinguish a parse failure from a real wait timeout.

## Prepare WinRE without changing C: security

Verify the actual image; reagentc reporting Enabled is not proof its WIM exists.
PowerShell GLOBALROOT listings can be inconclusive. Under covered scope, mount
only the exact recovery partition at a free temporary letter, preserve ACLs and
remove the mount afterward. Search only the expected recovery locations; keep
a hash-verified Winre.wim backup on protected C: before destructive recovery work.

Create a new GPT recovery partition with type
de94bba4-06d1-4d40-a16a-bfd50179d6ac BEFORE NTFS formatting. Formatting basic data
first allowed Windows Device Encryption to claim a test volume; changing type
afterward did not make it a valid recovery destination. Set/verify attributes
0x8000000000000001 (required/no default drive letter), restore the image, restrict
the Recovery directory to SYSTEM/Administrators and verify the WIM hash.

WinRE needs unencrypted recovery tools. Never infer permission to decrypt or
suspend C:, relax global encryption policy, change Secure Boot/TPM/UAC or capture
recovery keys. A RAW volume may reflect failed host writes, not just encryption.
Inspect both filesystem and narrow non-secret encryption status. A normal
unencrypted recovery volume may have no BitLocker management object; that cmdlet
error alone is not evidence of encrypted or corrupt data. Do not retry unchanged
decryption failures or wipe a volume without exact scope and a verified backup.

After DiskPart changes, refresh storage or use a fresh process and query the
known volume UniqueId; DriveLetter selectors can omit hidden recovery volumes.
SupportedSize min=max=current means no in-place shrink was offered. Never force
it; a smaller recreation needs explicit deletion/format scope and recovery plan.
Choose size from image plus update headroom, not remaining disk space alone.
Require at least250MiB free after restoration and explain the chosen allocation.

Enable WinRE and verify its actual new location and image hash BEFORE deleting
an obsolete recovery partition. Bind deletion to exact GUID, offset, size and
type, not just partition number. Recheck active recovery after deletion; do not
assume numbering remains unchanged. C: extension is a separate requested step.

Verify final partition sizes/layout, C: protection and actual encryption state,
Secure Boot, WinRE enabled location/hash, recovery attributes, no temporary drive
letter and no fresh host I/O errors after real writes. Report a clean dirty bit
as that, not a full integrity scan. Keep failed states and unfinished work explicit.
