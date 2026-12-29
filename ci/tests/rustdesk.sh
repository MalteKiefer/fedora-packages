# shellcheck shell=bash
gui rustdesk
[ -f /usr/lib/systemd/system/rustdesk.service ] || fail "unit missing"
