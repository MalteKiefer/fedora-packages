# shellcheck shell=bash
getcap /usr/bin/sniffnet | grep -q cap_net_raw || fail "capabilities missing"
[ "$(stat -c '%a %G' /usr/bin/sniffnet)" = "750 sniffnet" ] || fail "wrong mode or group"
# The container may not grant these capabilities: start a copy without them
install -m0755 /usr/bin/sniffnet /tmp/sniffnet
gui /tmp/sniffnet
