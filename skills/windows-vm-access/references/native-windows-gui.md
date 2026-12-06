# Native Windows GUI and PCAN transport testing

Optional phase-specific guidance. Read the parent access skill first. Follow
live signed scope, exact target identity, existing credentials, security controls
and device ownership. This file grants no installation, takeover or configuration.

## Build identity and test assets

- Build with native Windows MSVC/Rust and the required Windows SDK. Record the
  exact executable hash, source snapshot and installed tool versions. A Linux
  build, cross-compile or fixture executable is not the production Windows app.
- Preserve the shared source. Use an isolated frozen guest copy for a test
  candidate; do not call it the latest shared source when that source is changing.
- Include embedded viewer/assets and read-only firmware fixtures required by
  tests. Verify their source/manifest hashes. A fixture package is not flashed
  firmware or hardware qualification.
- Reconcile installer effects before retrying. A wrapper with an unavailable
  ExitCode is not proof the installer failed; verify the real component and log.
- Verify the actual vendor DLL and signature. Check an adjacent app-directory
  DLL as well as System32 so that a fixture library cannot masquerade as hardware.

## GUI execution and input

- SSH desktop execution can fail to create a usable GPU surface even when the
  same executable works in the existing interactive desktop. Preserve both
  results and use the supported interactive session; do not override the renderer
  or weaken graphics/Windows security merely to clear the test.
- A temporary test-owned task using the already logged-in user, Interactive
  logon and RunLevel Limited is an execution-context tool, not elevation. It
  must have live coverage, a finite runtime and exact cleanup. Never bypass
  login/UAC or create a privileged task as an access workaround.
- Resolve the actual app window/PID. Account for GetDpiForWindow and coordinate
  scaling; preserve native screenshots and label normalized derivatives. Check
  controls visually before clicking, activate the intended window and space
  messages. Never inject input into unknown windows or credential prompts.
- Keep every assertion and acceptance check intact when correcting coordinates;
  test corrections do not change acceptance criteria.
  Distinguish simulated picker returns from native chooser return/cancel tests.
- Preserve failed aggregate reports. A targeted retest can establish an
  individual passing case, not a new all-cases aggregate pass.

## Live PCAN readiness

1. Verify exclusive ownership and exact adapter identity/physical path. Preserve
   original binding and CAN settings before handover. No physical/adapter reset
   or firmware write is implied by ordinary attachment.
2. Use protected SSH-only USB/IP with actual kernel-enforced loopback-only
   server access, not a publicly reachable listener. Validate the protections and
   end-to-end protocol once at startup. Arm bounded native-handback cleanup
   before export, within the live grant's session limit.
3. Attachment returning success is only one gate. Confirm present Windows PnP
   status, signed PEAK driver/API and an available PCAN channel. Driver readiness
   may lag device enumeration. Do not immediately run tests against an absent
   handle; wait for actual readiness, not an arbitrary claim that sleep fixed it.
4. An adapter check can return OK with a bitrate warning while no channel is
   usable. Verify successful open and real received frames with freshness over
   the chosen test window. Preserve zero-frame captures as functional failures,
   even when their capture process exits 0.
5. Close only test-owned clients before exclusive tests. A hardware-lock error
   is contention, not proof of driver failure. Do not kill the principal's GUI or reinstall
   drivers to clear a lock. Ask them to close it when needed.
6. Separate receive streaming from controller-query/configuration acceptance.
   A query timeout may involve command IDs/protocol or transport; it is not by
   itself proof that no pressure frames ever arrived. Record exact test windows.

## USB/IP route alternatives and diagnosis

- Direct usbip-win2 import can enumerate successfully but stall later. Preserve
  endpoint/driver errors and SSH timing. A VPN interruption can break transport;
  neither that hypothesis nor a firewall hypothesis is proved by a stale GUI.
- Under explicit transport-repair coverage, an alternative is Linux USB/IP VHCI
  on the VM host, followed by VirtualBox passthrough of only that imported PCAN.
  Reuse an existing signed/in-tree client and VM controller where possible. New
  drivers, controller changes or privilege grants need their own coverage.
- Bind the host import to the exact remote adapter through a dedicated
  loopback SSH forward. Resolve its current VHCI port, sysfs path and VirtualBox
  USB UUID, then attach that one device to the verified VM. Stop on ambiguous
  identity, existing use or unexpected competing imports.
- In this route Windows uses the vendor PEAK driver normally; Windows
  usbip.exe port is expected to be empty. Validate host import, VM capture,
  Windows PnP/API and actual Windows application reception instead.
- Prefer a bounded native-server versus Linux-client versus Windows-API/app
  comparison to blind reattachment. Keep network, driver and application causes
  distinct. Do not claim the defective component is proved by a workaround.
- Preserve runtime power controls and firewalls. Ordinary endpoint stalls are
  not authority to disable security, reset the adapter or install unsigned code.

## Evidence and handback

- Keep process exit, raw counts, per-second freshness, drops, errors and measured
  duration. Unknown hardware error counters are not zero. A 30-second success is
  not a long soak; earlier transient failures remain part of the result.
- Leave the working GUI/connection only within the principal's requested use and signed
  session limit. State the automatic handback time and whether reconnect/reboot
  persistence was actually implemented; a temporary route is not permanent setup.
- Cleanup in order: release app, detach the exact VM device, detach only the
  re-verified owned VHCI import, stop owned forwards/server and restore the
  original native binding/interface state. Preserve shared SSH masters and
  unrelated USB devices. Use the canonical host sudo GUI, not new sudo grants.
- If cleanup/reconnection cannot be proved, report the actual state and stop
  unchanged retries. Do not describe a queued panel or merely running wrapper
  as ready. Skill installation does not prove other chats reloaded its contents.

Assisted-by: Briar.
