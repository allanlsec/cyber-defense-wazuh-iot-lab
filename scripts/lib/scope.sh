#!/usr/bin/env bash
# Fixed reproduction network, not actual historical IP addresses.
set -euo pipefail
LAB_SOURCE=192.168.77.10
LAB_TARGET=192.168.77.20
confirm_scope() {
    command -v ip >/dev/null || { echo "ip command required" >&2; return 1; }
    local route
    route="$(ip -4 route get "$LAB_TARGET")"
    [[ " $route " == *" src $LAB_SOURCE "* && " $route " != *" via "* ]] ||
        { echo "Refusing: target not directly reachable from fixed lab source." >&2; return 1; }
    if [[ -n "$(ip -4 route show default)" || -n "$(ip -6 route show default)" ]]; then
        echo "Refusing: default route exists. Disconnect all lab uplinks first." >&2
        return 1
    fi
    echo "Confirm VirtualBox Internal Network, three authorized VMs, no bridged adapter."
    read -r -p "Type IOT-LAB-AUTHORIZED: " consent
    [[ "$consent" == IOT-LAB-AUTHORIZED ]] || { echo "Cancelled." >&2; return 1; }
}
