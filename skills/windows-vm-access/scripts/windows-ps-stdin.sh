#!/usr/bin/env bash
# Explicit, already-authorised target only. Never pass secret-bearing scripts.
set -euo pipefail

if [[ $# != 3 ]]; then
  printf 'Usage: bash windows-ps-stdin.sh SSH_TARGET KNOWN_HOSTS SCRIPT.ps1\n' >&2
  exit 2
fi
task_target=$1
task_known_hosts=$2
task_script=$3
[[ $task_target =~ ^[A-Za-z0-9_][A-Za-z0-9_.@:-]*$ ]] || { printf 'Invalid SSH target\n' >&2; exit 2; }
[[ -f $task_known_hosts && -r $task_known_hosts && -f $task_script && -r $task_script ]] || {
  printf 'A readable known-hosts file and script are required\n' >&2; exit 2;
}
task_known_hosts=$(realpath -e -- "$task_known_hosts")
[[ ! $task_known_hosts =~ [[:space:]] ]] || { printf 'Known-hosts path must not contain whitespace\n' >&2; exit 2; }
{
  printf '$ErrorActionPreference = "Stop"\ntry {\n & {\n'
  cat -- "$task_script"
  printf '\n }\n exit 0\n} catch {\n [Console]::Error.WriteLine($_.Exception.Message)\n exit 1\n}\n'
} | ssh -T -o BatchMode=yes -o IdentitiesOnly=yes \
  -o StrictHostKeyChecking=yes -o "UserKnownHostsFile=$task_known_hosts" \
  -o ConnectTimeout=6 -o ServerAliveInterval=15 -o ServerAliveCountMax=2 \
  "$task_target" powershell.exe -NoLogo -NoProfile -NonInteractive -Command -
