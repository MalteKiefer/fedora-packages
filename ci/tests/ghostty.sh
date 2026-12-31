# shellcheck shell=bash
ghostty --version
# The container has no GPU, Mesa's software driver renders
dnf -y -q install mesa-dri-drivers
gui ghostty
# A renderer failure is only logged, the process stays alive
if grep -q 'surface failed to initialize' /tmp/gui.log; then tail -30 /tmp/gui.log; fail "ghostty created no surface"; fi
