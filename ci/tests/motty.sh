# shellcheck shell=bash
# The container has no GPU, Mesa's software driver renders
dnf -y -q install mesa-vulkan-drivers
gui motty
