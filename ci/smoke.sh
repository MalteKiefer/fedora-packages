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

# Every menu entry must start a program that exists
while read -r d; do
  case $d in /usr/share/applications/*.desktop) ;; *) continue ;; esac
  exe=$(sed -nE 's/^Exec=(env +([A-Za-z_][A-Za-z_0-9]*=[^ ]* +)*)?("([^"]*)"|([^ "]+)).*/\4\5/p' "$d" | sed -n 1p)
  [ -z "${exe}" ] || command -v "${exe}" >/dev/null || fail "$d: Exec program ${exe} not found"
done < <(rpm -ql "${pkg}")

# No file may collide with a Fedora package, unless the spec declares the conflict
owners=$(rpm -ql "${pkg}" | while read -r f; do
    # Shared directories only: every path costs the query half a second
    case $f in
      /usr/bin/*|/usr/sbin/*|/etc/*|/usr/include/*) ;;
      /usr/share/applications/*|/usr/share/terminfo/*|/usr/share/mime/*|/usr/share/metainfo/*|/usr/share/icons/*) ;;
      /usr/share/man/*|/usr/share/locale/*|/usr/share/bash-completion/*|/usr/share/zsh/*|/usr/share/fish/*) ;;
      /usr/share/dbus-1/*|/usr/share/polkit-1/*|/usr/lib/udev/*|/usr/lib/systemd/*|/usr/lib/sysusers.d/*) ;;
      *) continue ;;
    esac
    [ -d "$f" ] || printf '%s\n' "$f"
  done | xargs -r -d '\n' -n 500 bash -c 'IFS=,; dnf -q repoquery --qf "%{name}\n" --file "$*"' _ | sort -u)
conflicts=$(rpm -q --conflicts "${pkg}")
for owner in ${owners}; do
  [ "${owner}" != "${pkg}" ] || continue
  ! grep -E "^${owner//+/\\+}( |\$)" <<< "${conflicts}" >/dev/null || continue
  rpm -q "${owner}" >/dev/null 2>&1 && had=1 || had=
  # Identical files may be shared, so only rpm can tell
  ok=1
  log=$(dnf -y install "${owner}" 2>&1) || ok=
  ! grep -E 'conflicts (with )?file|file .* conflicts' <<< "${log}" >/dev/null || fail "file conflict with ${owner}: ${log}"
  # Only a conflict the owner declares excuses a failed installation
  [ -n "${ok}" ] || grep -E "conflicts with ${pkg//+/\\+}([ <>=-]|\$)" <<< "${log}" >/dev/null ||
    fail "cannot install ${owner}, file conflict not ruled out: ${log}"
  # One owner must not block the next one
  [ -n "${had}" ] || [ -z "${ok}" ] || dnf -y -q remove --no-autoremove "${owner}" >/dev/null || :
done

# Start a GUI on a virtual display and expect it to survive
gui() {
  dnf -y -q install xorg-x11-server-Xvfb dbus-daemon xorg-x11-xauth xwininfo
  id gui &>/dev/null || useradd -m gui
  runuser -u gui -- env HOME=/home/gui XDG_RUNTIME_DIR=/tmp/xr \
      WEBKIT_DISABLE_DMABUF_RENDERER=1 WEBKIT_DISABLE_SANDBOX_THIS_IS_DANGEROUS=1 bash -c '
    mkdir -p -m 700 $XDG_RUNTIME_DIR
    Xvfb :9 -screen 0 1280x800x24 >/dev/null 2>&1 & x=$!; sleep 2
    DISPLAY=:9 dbus-run-session -- bash -c '\''"$@" >/tmp/gui.log 2>&1 & p=$!; sleep 25; kill -0 $p; r=$?; if xwininfo -root -tree | grep -E "\"(Error|Goose Failed to Start)\": \(" >/dev/null; then echo "error dialog on screen" >&2; r=1; fi; kill $p 2>/dev/null; exit $r'\'' _ "$@"
    r=$?; kill $x; exit $r' _ "$@" || { tail -30 /tmp/gui.log; fail "$1 exited or showed an error"; }
  # Electron stays alive after an exception in its main process
  ! grep -F 'A JavaScript error occurred in the main process' /tmp/gui.log >/dev/null || { tail -30 /tmp/gui.log; fail "$1: main process error"; }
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
  [ -s /tmp/printed.prn ] || { tail -50 /var/log/cups/error_log 2>/dev/null || :; fail "no printer data"; }
  [ -z "$(lpstat -W not-completed)" ] || { tail -50 /var/log/cups/error_log 2>/dev/null || :; fail "print job not completed"; }
}

ppd_of() { rpm -ql "${pkg}" | grep -E "$1" | sed -n 1p; }

test_file=$(dirname "$0")/tests/${pkg}.sh
[ -f "${test_file}" ] || fail "no smoke test for ${pkg}, add ci/tests/${pkg}.sh"
# shellcheck source=/dev/null
. "${test_file}"
# Uninstalling must work too
dnf -y -q remove "${pkg}" || fail "uninstall failed"
echo "OK: ${pkg}"
