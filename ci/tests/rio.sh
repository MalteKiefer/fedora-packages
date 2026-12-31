# shellcheck shell=bash
# Loaded at runtime. Checked before the test tools pull them in
for lib in libvulkan.so.1 libwayland-client.so.0 libxkbcommon.so.0; do
  ldconfig -p | grep "${lib} " >/dev/null || fail "${lib} is not installed"
done
rio --version
# Wayland only, Xvfb will not do
dnf -y -q install weston mesa-vulkan-drivers
useradd -m gui
# shellcheck disable=SC2016
runuser -u gui -- env HOME=/home/gui XDG_RUNTIME_DIR=/tmp/xr bash -c '
  mkdir -p -m 700 "$XDG_RUNTIME_DIR"
  weston --backend=headless --socket=wayland-9 >/tmp/weston.log 2>&1 & w=$!; sleep 3
  WAYLAND_DISPLAY=wayland-9 rio >/tmp/gui.log 2>&1 & p=$!; sleep 25
  kill -0 $p; r=$?; kill $p $w 2>/dev/null; exit $r' || { tail -30 /tmp/gui.log /tmp/weston.log; fail "rio exited"; }

# The X11 build
rpm -q rio-x11
for lib in libX11.so.6 libX11-xcb.so.1 libXi.so.6 libxkbcommon-x11.so.0; do
  ldconfig -p | grep "${lib} " >/dev/null || fail "${lib} is not installed"
done
grep -qx 'Exec=rio-x11' /usr/share/applications/rio-x11.desktop || fail "menu entry starts the wrong binary"
rio-x11 --version
gui rio-x11
dnf -y -q remove rio-x11
