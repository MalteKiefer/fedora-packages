# shellcheck shell=bash
gui /usr/bin/mqttx --no-sandbox
if grep -q 'ConnectionInit error' /tmp/gui.log; then fail "database did not open"; fi
