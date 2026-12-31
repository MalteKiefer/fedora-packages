# shellcheck shell=bash
# Loaded at runtime. Checked before the test tools pull them in
for lib in libvulkan.so.1 libX11.so.6 libX11-xcb.so.1 libXi.so.6 libxkbcommon-x11.so.0; do
  ldconfig -p | grep "${lib} " >/dev/null || fail "${lib} is not installed"
done
rio --version
dnf -y -q install mesa-vulkan-drivers
gui rio
