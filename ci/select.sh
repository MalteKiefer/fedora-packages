#!/bin/bash
# Print the spec files to test as a JSON list.
# MANUAL_SPECS: explicit list, BASE_SHA: base of a pull request, neither (weekly run): all.
set -euo pipefail
cd "$(dirname "$0")/.."

if [ -n "${MANUAL_SPECS:-}" ]; then
  specs=$(printf '%s\n' ${MANUAL_SPECS})
elif [ -n "${BASE_SHA:-}" ]; then
  changed=$(git diff --name-only "${BASE_SHA}...HEAD")
  specs=$(grep -E '^[^/]+\.spec$' <<< "${changed}" || true)
  # A changed test builds its own package
  specs+=$'\n'$(sed -nE 's|^ci/tests/([^/]+)\.sh$|\1.spec|p' <<< "${changed}")
  for file in $(grep -E '^[^/]+\.(patch|sig|tar\.gz)$' <<< "${changed}" || true); do
    name=${file%.patch}
    specs+=$'\n'$(grep -lF "${name}" *.spec || true)
    [[ ${file} == *.sig ]] && specs+=$'\n'tutanota-desktop.spec
    [[ ${file} == *.tar.gz ]] && specs+=$'\n'epson-inkjet-printer-escpr2.spec
  done
  # A deleted spec or a foreign file in ci/tests must not hide the fallback below
  specs=$(for s in ${specs}; do [ ! -f "$s" ] || echo "$s"; done)
  # Shared tooling: a pull request without any package tests all of them, one with
  # packages only tests those. The weekly run covers the rest.
  if [ -z "${specs//[[:space:]]/}" ] &&
     grep -qE '^(ci/(build|smoke|select)\.sh|\.copr/Makefile|\.github/workflows/(pr-build|build-fedora)\.yml)$' <<< "${changed}"; then
    specs=$(ls *.spec)
  fi
else
  specs=$(ls *.spec)
fi

# Only existing spec files in the repository root
list=$(for s in ${specs}; do if [[ ${s} == *.spec && ${s} != */* && -f ${s} ]]; then echo "${s}"; fi; done | sort -u)
printf '['; printf '%s\n' ${list} | awk 'NF {printf "%s\"%s\"", sep, $0; sep=","}'; printf ']\n'
