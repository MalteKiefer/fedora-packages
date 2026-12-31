# shellcheck shell=bash
getent passwd jdownloader >/dev/null || fail "service user missing"
[ -f /usr/lib/systemd/system/jdownloader.service ] || fail "unit missing"
out=$(runuser -u jdownloader -- JDownloaderHeadlessCtl status 2>&1) || true
[ "${out}" = $'[global JDownloader scope]\nJDownloader is currently not running' ] || fail "wrapper broken: ${out}"
for f in /opt/JDownloaderScripts/*; do bash -n "$f" || fail "syntax error in $f"; done
# shellcheck disable=SC2016
for f in $(grep -ho '\$THIS_PATH/[A-Za-z0-9._-]*' /opt/JDownloaderScripts/* | sort -u); do
  [ -f "/opt/JDownloaderScripts/${f#*/}" ] || fail "sourced file ${f#*/} is not packaged"
done
