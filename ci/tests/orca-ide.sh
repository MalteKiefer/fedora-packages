# shellcheck shell=bash
orca-ide --version >/dev/null || fail "CLI launcher broken"
gui /opt/Orca/orca-ide --no-sandbox
