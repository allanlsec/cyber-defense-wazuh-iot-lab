#!/usr/bin/env bash
# Reconstruction only. https://nmap.org/book/man.html
set -euo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/../lib/scope.sh"
[[ $# -eq 0 ]] || { echo "No target override permitted." >&2; exit 2; }
command -v nmap >/dev/null
command -v timeout >/dev/null
confirm_scope
# TCP connect: fixed target and three explicit ports, no NSE or broad scan.
timeout 60s nmap -n -sT -p 22,80,443 "$LAB_TARGET"
