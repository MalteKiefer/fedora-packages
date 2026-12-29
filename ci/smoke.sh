#!/bin/bash
# Test an installed package in a disposable Fedora container, as root.
# Usage: smoke.sh PACKAGE
set -euo pipefail
pkg=$1
fail() { echo "FAIL: $*" >&2; exit 1; }

# Every shipped binary must find its libraries (the Qt shims of Chromium are optional)
missing=$(rpm -ql "${pkg}" | while read -r f; do
  [ -f "$f" ] && [ ! -L "$f" ] && [ "$(head -c4 "$f" | tail -c3 | tr -d '\0')" = ELF ] || continue
  case $f in *libqt[56]_shim.so|*/prebuilds/darwin*|*/prebuilds/win32*|*/prebuilds/linux-arm*|*musl*) continue ;;
    # Unused parts of the Qt bundle of Bridge
    /usr/lib/protonmail/bridge/qml/*) continue ;;
    */bridge/plugins/designer/*|*/bridge/plugins/egldeviceintegrations/*|*/bridge/plugins/help/*|*/bridge/plugins/position/*|*/bridge/plugins/qmllint/*|*/bridge/plugins/qmlls/*|*/bridge/plugins/sqldrivers/*|*/bridge/plugins/webview/*) continue ;;
  esac
  LD_LIBRARY_PATH=$(dirname "$f"):/opt/Obsidian:/opt/zen:/usr/share/rustdesk/lib:/usr/lib/protonmail/bridge/lib:/opt/Wave:/opt/Tabby ldd "$f" 2>/dev/null | awk -v f="$f" '/not found/ {print f": "$1}'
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

flutter_test() {
  useradd -m member; useradd -m outsider; usermod -aG flutter member
  runuser -l member -c 'flutter --version && dart --version && flutter create --platforms=linux app && cd app && flutter build linux'
  if runuser -l outsider -c 'flutter --version'; then fail "non-member can run flutter"; fi
  [ -z "$(find /usr/lib64/flutter -perm -o+w ! -type l)" ] || fail "world-writable files in the SDK"
}

case ${pkg} in
  claude-code)            claude --version ;;
  starship)               starship --version && starship prompt --path /tmp >/dev/null ;;
  yazi)                   yazi --version && ya --version ;;
  flutter)                flutter_test ;;
  obsidian)               gui obsidian --no-sandbox ;;
  tutanota-desktop)       gui tutanota-desktop --no-sandbox ;;
  claude-desktop)         gui claude-desktop --no-sandbox ;;
  chatgpt-desktop)        gui chatgpt --no-sandbox ;;
  proton-authenticator)   gui proton-authenticator ;;
  handy)                  gui handy ;;
  veracrypt)              veracrypt --text --test </dev/null   # cipher self tests
                          gui veracrypt ;;
  veracrypt-console)      veracrypt --text --test </dev/null ;;
  proton-pass)            gui proton-pass --no-sandbox ;;
  lumo)                   gui lumo-desktop ;;
  proton-meet)            gui proton-meet --no-sandbox ;;
  protonmail-bridge)      gui protonmail-bridge ;;
  element-desktop)        gui element-desktop --no-sandbox ;;
  rustdesk)               gui rustdesk
                          [ -f /usr/lib/systemd/system/rustdesk.service ] || fail "unit missing" ;;
  zen-browser)            gui zen-browser ;;
  rio)                    rio --version ;;
  waveterm)               gui waveterm --no-sandbox ;;
  tabby)                  gui tabby --no-sandbox ;;
  mattermost-desktop)     gui mattermost-desktop --no-sandbox ;;
  ghostty)                ghostty --version ;;
  jdownloader2)           getent passwd jdownloader >/dev/null || fail "service user missing"
                          [ -f /usr/lib/systemd/system/jdownloader.service ] || fail "unit missing" ;;
  brother-*)              print_test "$(ppd_of '/cups/model/.*\.ppd$')" ;;
  epson-inkjet-printer-escpr)  print_test "$(ppd_of 'L375_Series.*\.ppd')" ;;
  epson-inkjet-printer-escpr2) print_test "$(ppd_of 'EC-4020_Series.*\.ppd')" ;;
  *)                      fail "no smoke test for ${pkg}, add one to ci/smoke.sh" ;;
esac
echo "OK: ${pkg}"
