# Grok Build (xAI terminal agent) for Fedora (COPR), repack of the official binary

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# The binary release carries no license files, take them from the source repository
%global         license_commit 2bdd1d6a6369de0e8c68132ea4539e9abd9e14a8

Name:           grok-build
Version:        1.0.122
Release:        1%{?dist}
Summary:        xAI coding agent for the terminal
License:        Apache-2.0
URL:            https://github.com/xai-org/grok-build

Source0:        https://x.ai/cli/grok-%{version}-linux-x86_64.zst
Source1:        https://raw.githubusercontent.com/xai-org/grok-build/%{license_commit}/LICENSE#/grok-build.LICENSE
Source2:        https://raw.githubusercontent.com/xai-org/grok-build/%{license_commit}/THIRD-PARTY-NOTICES#/grok-build.THIRD-PARTY-NOTICES

ExclusiveArch:  x86_64

BuildRequires:  zstd

Recommends:     git
Recommends:     ripgrep

%description
Grok Build is xAI's coding agent for the terminal, the command is grok. This
package installs the official binary. Updates come through the package
manager, the built-in updater is disabled.

%prep
echo '0bd78bb58cd8289a6264d8904dfaaff257660d91d12bb9bf235bd6afcbe00164  %{SOURCE0}' | sha256sum -c -
echo '116f7778b9802e569b7fa3a532b17bd80eb13c67837def01eed093d4ea472f28  %{SOURCE1}' | sha256sum -c -
echo 'dcbdd42b8fe45aa28f67a7b9e82d9feadec2b958c050158aeaac460eba651d07  %{SOURCE2}' | sha256sum -c -
cp %{SOURCE1} LICENSE
cp %{SOURCE2} THIRD-PARTY-NOTICES

%build
# Prebuilt, nothing to compile.

%install
mkdir -p %{buildroot}/opt/grok-build/bin %{buildroot}%{_bindir}
zstd -q -d %{SOURCE0} -o %{buildroot}/opt/grok-build/bin/grok
chmod 0755 %{buildroot}/opt/grok-build/bin/grok
cat > %{buildroot}%{_bindir}/grok << 'WRAPPER'
#!/bin/sh
export GROK_DISABLE_AUTOUPDATER=1
exec /opt/grok-build/bin/grok "$@"
WRAPPER
chmod 0755 %{buildroot}%{_bindir}/grok

%files
%license LICENSE THIRD-PARTY-NOTICES
/opt/grok-build
%{_bindir}/grok

%changelog
* Tue Dec 29 2026 Malte Kiefer - 1.0.122-1
- Initial packaging
