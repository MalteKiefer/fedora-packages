# shellcheck shell=bash
getent passwd jdownloader >/dev/null || fail "service user missing"
[ -f /usr/lib/systemd/system/jdownloader.service ] || fail "unit missing"
