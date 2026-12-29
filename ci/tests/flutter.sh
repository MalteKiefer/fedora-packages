# shellcheck shell=bash
flutter_test() {
  useradd -m member; useradd -m outsider; usermod -aG flutter member
  runuser -l member -c 'flutter --version && dart --version && flutter create --platforms=linux app && cd app && flutter build linux'
  if runuser -l outsider -c 'flutter --version'; then fail "non-member can run flutter"; fi
  [ -z "$(find /usr/lib64/flutter -perm -o+w ! -type l)" ] || fail "world-writable files in the SDK"
}
flutter_test
