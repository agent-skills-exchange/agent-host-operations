#!/usr/bin/env bash
# Graphical sudo helper for Cursor agents (no TTY).
#
# Laptop login auth — NOT the YubiKey PIN.
#
# Modes:
#   Wrapper (fingerprint by default; password on request):
#     …/sudo-askpass-gui.sh --run <cmd> [args…]
#     …/sudo-gui.sh <cmd> [args…]          # symlink/wrapper
#     SUDO_GUI_METHOD=password|ask|fingerprint  (default: fingerprint)
#
#   Askpass (password only — used by Password path):
#     SUDO_ASKPASS_PASSWORD_ONLY=1 SUDO_ASKPASS=…/sudo-askpass-gui.sh sudo -A …
#
# Fingerprint cannot be completed inside askpass (sudo -A only accepts a
# password string). The --run wrapper uses PAM fprintd via `sudo -v`, then
# runs the target sudo in the same PTY (for tty-scoped timestamps). If
# fingerprint fails, choose the explicit password path.
#
# Do NOT show Fingerprint/Password chooser by default — agents should just
# trigger fingerprint. A non-TTY/global sudo cache can
# skip the prompt; tty-scoped timestamps cannot be reused across new PTYs.
set -euo pipefail

SELF="${BASH_SOURCE[0]}"
DIR="$(cd "$(dirname "$SELF")" && pwd)"
TITLE="${SUDO_ASKPASS_TITLE:-Laptop auth (NOT YubiKey PIN)}"

require_gui() {
  if [[ -z "${DISPLAY:-}${WAYLAND_DISPLAY:-}" ]]; then
    echo "sudo-gui: no desktop display; cannot open an authentication dialog" >&2
    return 1
  fi
  if ! command -v zenity >/dev/null 2>&1; then
    echo "sudo-gui: zenity is required for graphical authentication" >&2
    return 1
  fi
}

cancel_fingerprint() {
  local sudo_pid="$1" auth_pgid child_pid child_pgid attempt stopped_group=0
  auth_pgid="$(ps -o pgid= -p "$sudo_pid" 2>/dev/null || true)"
  auth_pgid="${auth_pgid//[[:space:]]/}"
  if [[ "$auth_pgid" == "$sudo_pid" ]]; then
    # setsid makes the script/sudo tree a separate process group.
    kill -TERM -- "-$auth_pgid" 2>/dev/null || true
    sleep 0.2
    if kill -0 -- "-$auth_pgid" 2>/dev/null; then
      kill -KILL -- "-$auth_pgid" 2>/dev/null || true
    fi
    stopped_group=1
  else
    # setsid forks when its caller is already a process-group leader. Kill
    # the child session, not only the waiting setsid parent.
    for ((attempt = 0; attempt < 20; attempt++)); do
      child_pid="$(ps -o pid= --ppid "$sudo_pid" 2>/dev/null | awk 'NR == 1 {print $1}' || true)"
      if [[ "$child_pid" =~ ^[0-9]+$ ]]; then
        child_pgid="$(ps -o pgid= -p "$child_pid" 2>/dev/null || true)"
        child_pgid="${child_pgid//[[:space:]]/}"
        if [[ "$child_pgid" == "$child_pid" ]]; then
          kill -TERM -- "-$child_pgid" 2>/dev/null || true
          sleep 0.2
          if kill -0 -- "-$child_pgid" 2>/dev/null; then
            kill -KILL -- "-$child_pgid" 2>/dev/null || true
          fi
          stopped_group=1
          break
        fi
      fi
      sleep 0.05
    done
    if (( ! stopped_group )); then
      echo "sudo-gui: could not inspect auth session; terminating direct children" >&2
      pkill -TERM -P "$sudo_pid" 2>/dev/null || true
      sleep 0.2
      pkill -KILL -P "$sudo_pid" 2>/dev/null || true
    fi
    kill -TERM "$sudo_pid" 2>/dev/null || true
  fi
  wait "$sudo_pid" 2>/dev/null || true
}

_fingerprint_exit_cleanup() {
  local rc=$?
  trap - EXIT INT TERM
  if [[ -n "${sudo_pid:-}" ]] && kill -0 "$sudo_pid" 2>/dev/null; then
    cancel_fingerprint "$sudo_pid"
  fi
  if [[ -n "${hint:-}" ]]; then
    kill "$hint" 2>/dev/null || true
    wait "$hint" 2>/dev/null || true
  fi
  if [[ -n "${auth_marker:-}" ]]; then
    rm -f -- "$auth_marker"
  fi
  if [[ -n "${proceed_marker:-}" ]]; then
    rm -f -- "$proceed_marker"
  fi
  return "$rc"
}

_run_fingerprint() {
  require_gui || return 1
  for dependency in script setsid ps pkill awk stty; do
    if ! command -v "$dependency" >/dev/null 2>&1; then
      echo "sudo-gui: $dependency is required for cancellable fingerprint authentication; use SUDO_GUI_METHOD=password if available" >&2
      return 1
    fi
  done
  # Ensure PAM fprintd can run (askpass would force password-only).
  unset SUDO_ASKPASS || true

  # Wait UI: fingerprint or Cancel authentication, never an OK button.
  local hint hint_rc hint_state dialog_input_fd sudo_rc=1 auth_timeout="${SUDO_GUI_FINGERPRINT_TIMEOUT:-30}" deadline
  local auth_marker proceed_marker escaped_marker escaped_proceed escaped_command
  if [[ ! "$auth_timeout" =~ ^[1-9][0-9]{0,2}$ ]] || (( 10#$auth_timeout > 300 )); then
    echo "sudo-gui: SUDO_GUI_FINGERPRINT_TIMEOUT must be 1-300 seconds" >&2
    return 2
  fi
  deadline=$((SECONDS + 10#$auth_timeout))
  auth_marker="$(mktemp)"
  proceed_marker="$(mktemp)"
  printf -v escaped_marker '%q' "$auth_marker"
  printf -v escaped_proceed '%q' "$proceed_marker"
  # Bash does not re-parse backslashes from this variable expansion. The
  # script child's Bash parses the %q-quoted arguments exactly once.
  printf -v escaped_command '%q ' "$@"
  escaped_command="${escaped_command% }"
  coproc AUTH_DIALOG {
    exec zenity --progress --pulsate --auto-close --title="$TITLE" --width=400 \
      --text="Touch the fingerprint sensor to run:
$escaped_command" \
      --cancel-label="Cancel authentication" \
      2>/dev/null
  }
  hint=$AUTH_DIALOG_PID
  dialog_input_fd="${AUTH_DIALOG[1]}"

  # Keep validation and the target command on the same PTY for sudoers
  # timestamp_type=tty. The inner shell waits for the wrapper to close and
  # resolve the dialog before the target can start.
  SHELL=/bin/bash setsid -w script -qefc \
    "stty -onlcr -echo && sudo -v && printf ready > $escaped_marker && until [[ -s $escaped_proceed ]]; do (( SECONDS < $((10#$auth_timeout + 5)) )) || exit 1; sleep 0.02; done && exec sudo -n -- $escaped_command" \
    /dev/null </dev/null &
  local sudo_pid=$!
  trap '_fingerprint_exit_cleanup' EXIT
  trap 'exit 130' INT
  trap 'exit 143' TERM

  while kill -0 "$sudo_pid" 2>/dev/null; do
    hint_state="$(ps -o stat= -p "$hint" 2>/dev/null || true)"
    if [[ "$hint_state" == *Z* ]] || { [[ -z "$hint_state" ]] && ! kill -0 "$hint" 2>/dev/null; }; then
      # Cancel or dialog failure must stop the whole sudo process group.
      cancel_fingerprint "$sudo_pid"
      sudo_pid=''
      rm -f "$auth_marker" "$proceed_marker"
      trap - EXIT INT TERM
      echo "sudo-gui: fingerprint authentication cancelled or dialog closed" >&2
      exit 1
    fi
    if [[ -s "$auth_marker" ]]; then
      # Only Zenity's normal auto-close is approval to release the target.
      # A Cancel/close wins if its pipe is gone or wait returns nonzero.
      trap '' PIPE
      if ! printf '100\n' >&"$dialog_input_fd"; then
        trap - PIPE
        cancel_fingerprint "$sudo_pid"
        sudo_pid=''
        rm -f "$auth_marker" "$proceed_marker"
        trap - EXIT INT TERM
        echo "sudo-gui: fingerprint authentication cancelled or dialog closed" >&2
        exit 1
      fi
      trap - PIPE
      while :; do
        hint_state="$(ps -o stat= -p "$hint" 2>/dev/null || true)"
        if [[ "$hint_state" == *Z* ]] || { [[ -z "$hint_state" ]] && ! kill -0 "$hint" 2>/dev/null; }; then
          break
        fi
        if (( SECONDS >= deadline )); then
          cancel_fingerprint "$sudo_pid"
          sudo_pid=''
          kill "$hint" 2>/dev/null || true
          wait "$hint" 2>/dev/null || true
          rm -f "$auth_marker" "$proceed_marker"
          trap - EXIT INT TERM
          echo "sudo-gui: fingerprint dialog timed out after authentication" >&2
          exit 1
        fi
        sleep 0.1
      done
      wait "$hint" && hint_rc=0 || hint_rc=$?
      hint=''
      if (( hint_rc != 0 )); then
        cancel_fingerprint "$sudo_pid"
        sudo_pid=''
        rm -f "$auth_marker" "$proceed_marker"
        trap - EXIT INT TERM
        echo "sudo-gui: fingerprint authentication cancelled or dialog closed" >&2
        exit 1
      fi
      printf proceed > "$proceed_marker"
      wait "$sudo_pid" && sudo_rc=0 || sudo_rc=$?
      sudo_pid=''
      rm -f "$auth_marker" "$proceed_marker"
      trap - EXIT INT TERM
      return "$sudo_rc"
    fi
    if (( SECONDS >= deadline )); then
      cancel_fingerprint "$sudo_pid"
      sudo_pid=''
      kill "$hint" 2>/dev/null || true
      wait "$hint" 2>/dev/null || true
      rm -f "$auth_marker" "$proceed_marker"
      trap - EXIT INT TERM
      echo "sudo-gui: fingerprint timed out; use SUDO_GUI_METHOD=password" >&2
      exit 1
    fi
    sleep 0.1
  done
  wait "$sudo_pid" && sudo_rc=0 || sudo_rc=$?
  sudo_pid=''
  kill "$hint" 2>/dev/null || true
  wait "$hint" 2>/dev/null || true
  if [[ -s "$auth_marker" ]]; then
    rm -f "$auth_marker" "$proceed_marker"
    trap - EXIT INT TERM
    return "$sudo_rc"
  fi
  rm -f "$auth_marker" "$proceed_marker"
  trap - EXIT INT TERM

  (( sudo_rc == 0 )) && sudo_rc=1
  echo "sudo-gui: fingerprint sudo failed (exit $sudo_rc); check fprintd enrollment/PAM or use SUDO_GUI_METHOD=password" >&2
  return "$sudo_rc"
}

_run_password() {
  require_gui || return 1
  local escaped_command
  printf -v escaped_command '%q ' "$@"
  escaped_command="${escaped_command% }"
  exec env SUDO_ASKPASS="$DIR/sudo-askpass-gui.sh" \
    SUDO_ASKPASS_PASSWORD_ONLY=1 \
    SUDO_GUI_COMMAND_DISPLAY="$escaped_command" \
    sudo -A "$@"
}

_run_chooser() {
  [[ $# -ge 1 ]] || {
    echo "usage: $SELF --run <command> [args…]" >&2
    exit 2
  }

  # Only a cache visible from this non-TTY context can skip the dialog.
  if sudo -n -v 2>/dev/null; then
    exec sudo -n -- "$@"
  fi

  local method="${SUDO_GUI_METHOD:-fingerprint}"
  if [[ "$method" == "ask" ]]; then
    require_gui || return 1
    method="$(
      zenity --list --radiolist \
        --title="$TITLE" \
        --text="Authenticate to run as root:
$*" \
        --column= --column=Method \
        TRUE "Fingerprint" \
        FALSE "Password" \
        --width=440 --height=240 \
        2>/dev/null
    )" || exit 1
  fi

  case "$method" in
    [Ff]ingerprint|"")
      _run_fingerprint "$@"
      ;;
    [Pp]assword)
      _run_password "$@"
      ;;
    *)
      echo "unknown SUDO_GUI_METHOD=$method (use fingerprint|password|ask)" >&2
      exit 2
      ;;
  esac
}

# Wrapper: explicit --run, or invoked as sudo-gui.sh
if [[ "${1:-}" == "--run" ]]; then
  shift
  _run_chooser "$@"
  exit $?
fi
if [[ "$(basename "$SELF")" == "sudo-gui.sh" ]]; then
  _run_chooser "$@"
  exit $?
fi

# --- Askpass mode (sudo -A invokes us; $1 is often the prompt string) ---
if [[ "${SUDO_ASKPASS_PASSWORD_ONLY:-}" == 1 ]]; then
  require_gui || exit 1
  exec zenity --entry --hide-text --title="$TITLE" \
    --text="Enter laptop password to run:
${SUDO_GUI_COMMAND_DISPLAY:-sudo request}" \
    2>/dev/null
fi

# Direct SUDO_ASKPASS=… sudo -A without wrapper: still offer a choice.
require_gui || exit 1
method="$(
  zenity --list --radiolist \
    --title="$TITLE" \
    --text="sudo is asking for credentials.
Fingerprint needs the wrapper (pick Fingerprint for instructions, or Password now)." \
    --column= --column=Method \
    TRUE "Password" \
    FALSE "Fingerprint (instructions)" \
    --width=480 --height=260 \
    2>/dev/null
)" || exit 1

if [[ "$method" == Fingerprint* ]]; then
  zenity --info --title="$TITLE" --width=460 \
    --text="Fingerprint cannot finish inside sudo -A askpass (askpass can only return a password).

Cancel this sudo and run:
${DIR}/sudo-gui.sh <command>

or:
${DIR}/sudo-askpass-gui.sh --run <command>" \
    2>/dev/null || true
  exit 1
fi

exec zenity --password --title="$TITLE" 2>/dev/null
