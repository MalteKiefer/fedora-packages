# shellcheck shell=bash
/usr/lib/Goose/resources/bin/goose --version >/dev/null || fail "goose backend does not run"
gui /usr/bin/goose-desktop --no-sandbox
