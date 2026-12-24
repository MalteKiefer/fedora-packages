#!/bin/bash
# Build one spec the way the release workflow does. Usage: build.sh SPEC OUTDIR
set -euo pipefail
cd "$(dirname "$0")/.."
spec=$1 out=$2

make -f .copr/Makefile srpm spec="${PWD}/${spec}" outdir="${out}/srpm"
dnf -y builddep "${out}"/srpm/*.src.rpm
rpmbuild --rebuild --define "_rpmdir ${out}/rpms" "${out}"/srpm/*.src.rpm
