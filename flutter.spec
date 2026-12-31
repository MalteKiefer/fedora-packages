# Flutter SDK RPM Spec for Fedora (COPR)
# Flutter ships a pre-built SDK bundle including Dart – we repackage it.

%global         flutter_version 3.50.4
%global         dart_version    3.14.4
%global         install_dir     %{_libdir}/flutter

Name:           flutter
Version:        %{flutter_version}
Release:        2%{?dist}
Summary:        Google's UI toolkit for building natively compiled applications
License:        BSD-3-Clause
URL:            https://flutter.dev

Source0:        https://storage.googleapis.com/flutter_infra_release/releases/stable/linux/flutter_linux_%{flutter_version}-stable.tar.xz

# Upstream publishes the Linux SDK archive for x86_64 only
ExclusiveArch:  x86_64

# Runtime dependencies for Flutter desktop / toolchain
Requires:       bash
Requires:       curl
Requires:       git
Requires:       unzip
Requires:       which
Requires:       xz
# Shared group that may write into the SDK
Requires(pre):  shadow-utils
Requires(post): acl
Requires(post): findutils
Requires(post): git
Requires(postun): git
# GTK / desktop embedding (flutter linux-desktop)
Requires:       gtk3-devel
Requires:       clang
Requires:       cmake
Requires:       ninja-build
Requires:       pkg-config
Requires:       libstdc++-devel

# Build dependencies (we only unpack, but rpmbuild still needs these)
BuildRequires:  tar
BuildRequires:  xz
BuildRequires:  git

# The SDK ships pre-built binaries – nothing to compile
%global         debug_package %{nil}

# Do not strip pre-built binaries
%define         __strip /bin/true

# Do not generate auto-provides / auto-requires from bundled libs
%global         __provides_exclude_from %{install_dir}/.*
%global         __requires_exclude_from %{install_dir}/.*

%description
Flutter is Google's portable UI toolkit for building beautiful, natively
compiled applications for mobile, web, and desktop from a single codebase.

This package installs the Flutter SDK (including Dart %{dart_version}) to
%{install_dir} and places wrapper scripts in /usr/bin.

Flutter writes into its SDK while it runs, so only members of the group
"flutter" (and root) can use it. Add yourself and log in again:
    sudo usermod -aG flutter $USER

%prep
echo '42e2c5ae1fb14b1653570b17d5f7b30d11cc3fb412d03e695ef8150bb8abf468  %{SOURCE0}' | sha256sum -c -
%setup -q -n flutter

%build
# Pre-built SDK – nothing to build.
# Run precache so all artifacts are present in the package.
export PUB_CACHE="%{_builddir}/.pub-cache"
bin/flutter precache --linux --web --android

%install
# Install the SDK tree
install -d %{buildroot}%{install_dir}
cp -a . %{buildroot}%{install_dir}/

# Drop CI metadata + transient caches. Keep .git: flutter tool refuses to
# run without it (bin/internal/shared.sh checks $FLUTTER_ROOT/.git).
# Wrapper scripts inject safe.directory to silence dubious-ownership.
rm -rf %{buildroot}%{install_dir}/.github \
       %{buildroot}%{install_dir}/.ci \
       %{buildroot}%{install_dir}/.pub-cache

# Flutter writes all over its SDK (bin/cache, .git, .dart_tool, lock files), so
# the whole tree is writable for the group "flutter" and nobody else.
# setgid keeps the group on new entries, ownership is set in %%post.
chmod -R g+w,o-w %{buildroot}%{install_dir}
find %{buildroot}%{install_dir} -type d -exec chmod g+s {} +

# Create wrapper scripts
install -d %{buildroot}%{_bindir}

cat > %{buildroot}%{_bindir}/flutter << 'WRAPPER'
#!/usr/bin/env bash
export FLUTTER_ROOT="%{install_dir}"
exec "${FLUTTER_ROOT}/bin/flutter" "$@"
WRAPPER
chmod 0755 %{buildroot}%{_bindir}/flutter

cat > %{buildroot}%{_bindir}/dart << 'WRAPPER'
#!/usr/bin/env bash
export FLUTTER_ROOT="%{install_dir}"
exec "${FLUTTER_ROOT}/bin/dart" "$@"
WRAPPER
chmod 0755 %{buildroot}%{_bindir}/dart

# Profile script for FLUTTER_ROOT / PUB_CACHE
install -d %{buildroot}%{_sysconfdir}/profile.d

cat > %{buildroot}%{_sysconfdir}/profile.d/flutter.sh << 'PROFILE'
export FLUTTER_ROOT="%{install_dir}"
export PUB_CACHE="${HOME}/.pub-cache"
PROFILE
chmod 0644 %{buildroot}%{_sysconfdir}/profile.d/flutter.sh

%pre
getent group flutter >/dev/null || groupadd -r flutter
exit 0

%post
# Also resets files left over from the former world-writable layout
chown -R root:flutter %{install_dir}
chmod -R g+w,o-w %{install_dir}
# Default ACL: files created by one member stay writable for the others
find %{install_dir} -type d \
    -exec chmod g+s {} + -exec setfacl -d -m u::rwx,g::rwx,o::rx {} +
# The checkout is owned by root: let git accept it for every caller
git config --system --get-all safe.directory 2>/dev/null | grep -qxF %{install_dir} || \
    git config --system --add safe.directory %{install_dir}

%postun
if [ $1 -eq 0 ]; then
    git config --system --unset-all safe.directory '^%{install_dir}$' 2>/dev/null || :
fi

%files
%license LICENSE
%doc README.md CONTRIBUTING.md
%{install_dir}
%{_bindir}/flutter
%{_bindir}/dart
%{_sysconfdir}/profile.d/flutter.sh

%changelog
* Wed Dec 30 2026 Malte Kiefer - 3.50.4-2
- Verify the source checksum
- Include the web and Android artifacts, fail if they cannot be fetched

* Thu Dec 24 2026 Malte Kiefer - 3.50.4-1
- Update to Flutter 3.50.4 (Dart 3.14.4)
- Make the SDK writable for the group flutter instead of everyone
- Fix flutter and dart aborting for non-root users when replacing engine.stamp
- Register safe.directory system-wide instead of in the wrappers
- Build for x86_64 only, upstream ships no aarch64 SDK archive
