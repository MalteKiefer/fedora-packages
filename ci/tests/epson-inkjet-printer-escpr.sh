# shellcheck shell=bash
print_test "$(ppd_of 'L375_Series.*\.ppd')"
grep -aq dsnd /tmp/printed.prn && grep -aq endj /tmp/printed.prn || fail "incomplete ESC/P-R job"
