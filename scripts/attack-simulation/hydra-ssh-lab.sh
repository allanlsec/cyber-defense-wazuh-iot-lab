#!/usr/bin/env bash
# Reconstruction: deliberately invalid credentials, fixed lab only.
# https://github.com/vanhauser-thc/thc-hydra/blob/master/hydra.1
# https://documentation.wazuh.com/current/proof-of-concept-guide/detect-brute-force-attack.html
set -euo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/../lib/scope.sh"
[[ $# -eq 0 ]] || { echo "No target, account or dictionary override permitted." >&2; exit 2; }
command -v hydra >/dev/null
command -v timeout >/dev/null
confirm_scope
echo "Confirm that iot-lab-nonexistent is NOT an account on IOT-LAB."
read -r -p "Type INVALID-TEST-USER: " consent
[[ "$consent" == INVALID-TEST-USER ]] || { echo "Cancelled." >&2; exit 1; }
# Use a private, disposable working directory; no restore file retained.
temp="$(mktemp -d)"
chmod 700 "$temp"
trap 'rm -rf -- "$temp"' EXIT
cd "$temp"
for n in $(seq 1 12); do printf 'invalid-demo-value-%02d
' "$n"; done > invalid-only.txt
# One worker, no real dictionary, 12 finite attempts, hard 90-second limit.
# If password auth is disabled, use example logs rather than weakening production.
timeout 90s hydra -I -l iot-lab-nonexistent -P invalid-only.txt -t 1 "ssh://$LAB_TARGET"
