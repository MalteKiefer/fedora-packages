# shellcheck shell=bash
/opt/SiYuan/resources/kernel/SiYuan-Kernel --version >/dev/null || fail "kernel does not start"
gui /usr/bin/siyuan --no-sandbox
