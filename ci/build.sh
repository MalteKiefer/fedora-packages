#!/bin/bash
# Build one spec the way the release workflow does. Usage: build.sh SPEC OUTDIR
set -euo pipefail
cd "$(dirname "$0")/.."
spec=$1 out=$2

make -f .copr/Makefile srpm spec="${PWD}/${spec}" outdir="${out}/srpm"
# For a checksum that has to be pinned by hand
sha256sum "${HOME}"/rpmbuild/SOURCES/* 2>/dev/null || :
dnf -y builddep "${out}"/srpm/*.src.rpm
rpmbuild --rebuild --define "_rpmdir ${out}/rpms" "${out}"/srpm/*.src.rpm
