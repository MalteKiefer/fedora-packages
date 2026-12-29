# shellcheck shell=bash
[ -x /usr/bin/orca-ide ] || fail "command missing"
gui /opt/Orca/orca-ide --no-sandbox
