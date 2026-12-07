#!/usr/bin/env bash
# Fingerprint-or-password GUI sudo for Cursor agents. See sudo-askpass-gui.sh.
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec "$DIR/sudo-askpass-gui.sh" --run "$@"
