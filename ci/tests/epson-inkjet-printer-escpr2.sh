# shellcheck shell=bash
print_test "$(ppd_of 'EC-4020_Series.*\.ppd')"
grep -aq endp /tmp/printed.prn && grep -aq endj /tmp/printed.prn || fail "incomplete ESC/P-R job"
