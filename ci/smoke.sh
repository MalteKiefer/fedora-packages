#!/bin/bash
# Test an installed package in a disposable Fedora container, as root.
# Usage: smoke.sh PACKAGE
# The test of each package lives in ci/tests/PACKAGE.sh and uses the helpers below.
set -euo pipefail
pkg=$1
fail() { echo "FAIL: $*" >&2; exit 1; }

# Every shipped binary must find its libraries (the Qt shims of Chromium are optional)
missing=$(rpm -ql "${pkg}" | while read -r f; do
  [ -f "$f" ] && [ ! -L "$f" ] && [ "$(head -c4 "$f" | tail -c3 | tr -d '\0')" = ELF ] || continue
  case $f in *libqt[56]_shim.so|*/prebuilds/darwin*|*/prebuilds/win32*|*/prebuilds/linux-arm*|*musl*) continue ;;
    # Android bridge of Flutter apps and the private Java runtime of TeleDrive
    */libdartjni.so|/opt/teledrive/lib/runtime/*) continue ;;
    # Unused parts of the Qt bundle of Bridge
    /usr/lib/protonmail/bridge/qml/*) continue ;;
    */bridge/plugins/designer/*|*/bridge/plugins/egldeviceintegrations/*|*/bridge/plugins/help/*|*/bridge/plugins/position/*|*/bridge/plugins/qmllint/*|*/bridge/plugins/qmlls/*|*/bridge/plugins/sqldrivers/*|*/bridge/plugins/webview/*) continue ;;
  esac
  LD_LIBRARY_PATH=$(dirname "$f"):/opt/Obsidian:/opt/zen:/usr/share/rustdesk/lib:/usr/lib/protonmail/bridge/lib:/opt/Wave:/opt/Tabby:/opt/Throne/usr/lib:/opt/gopeed/lib:/opt/kelivo/lib:/opt/serverbox/lib:/usr/share/localsend_app/lib ldd "$f" 2>/dev/null | awk -v f="$f" '/not found/ {print f": "$1}'
done)
[ -z "${missing}" ] || fail "missing libraries: ${missing}"

# Start a GUI on a virtual display and expect it to survive
gui() {
  dnf -y -q install xorg-x11-server-Xvfb dbus-daemon xorg-x11-xauth
  id gui &>/dev/null || useradd -m gui
  runuser -u gui -- env HOME=/home/gui XDG_RUNTIME_DIR=/tmp/xr \
      WEBKIT_DISABLE_DMABUF_RENDERER=1 WEBKIT_DISABLE_SANDBOX_THIS_IS_DANGEROUS=1 bash -c '
    mkdir -p -m 700 $XDG_RUNTIME_DIR
    Xvfb :9 -screen 0 1280x800x24 >/dev/null 2>&1 & x=$!; sleep 2
    DISPLAY=:9 dbus-run-session -- bash -c '\''"$@" >/tmp/gui.log 2>&1 & p=$!; sleep 25; kill -0 $p; r=$?; kill $p 2>/dev/null; exit $r'\'' _ "$@"
    r=$?; kill $x; exit $r' _ "$@" || { tail -30 /tmp/gui.log; fail "$1 exited"; }
}

# Print through a real CUPS queue into a file and expect printer data
print_test() {
  local ppd=$1
  dnf -y -q install cups
  grep -q '^FileDevice Yes' /etc/cups/cups-files.conf || echo 'FileDevice Yes' >> /etc/cups/cups-files.conf
  /usr/sbin/cupsd
  sleep 3
  rm -f /tmp/printed.prn; touch /tmp/printed.prn; chmod 666 /tmp/printed.prn
  lpadmin -p test -E -v file:///tmp/printed.prn -P "${ppd}"
  echo "test page" > /tmp/page.txt
  lp -d test /tmp/page.txt
  for _ in $(seq 60); do [ -s /tmp/printed.prn ] && [ -z "$(lpstat -W not-completed)" ] && break; sleep 2; done
  [ -s /tmp/printed.prn ] || { tail -50 /var/log/cups/error_log; fail "no printer data"; }
}

ppd_of() { rpm -ql "${pkg}" | grep -E "$1" | sed -n 1p; }

test_file=$(dirname "$0")/tests/${pkg}.sh
[ -f "${test_file}" ] || fail "no smoke test for ${pkg}, add ci/tests/${pkg}.sh"
# shellcheck source=/dev/null
. "${test_file}"
echo "OK: ${pkg}"
