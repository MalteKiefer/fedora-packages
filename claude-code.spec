# Claude Code for Fedora (COPR), repack of the official binary

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}

Name:           claude-code
Version:        2.1.358
Release:        2%{?dist}
Summary:        Agentic coding tool for the terminal
License:        LicenseRef-Anthropic-Proprietary
URL:            https://github.com/anthropics/claude-code

Source0:        https://downloads.claude.ai/claude-code-releases/%{version}/linux-x64/claude#/claude-%{version}
Source1:        https://raw.githubusercontent.com/anthropics/claude-code/6f27711e0498f3a631916231e1d8149db6ebc884/LICENSE.md#/claude-code.LICENSE

ExclusiveArch:  x86_64

Requires:       bash
Recommends:     git
Recommends:     ripgrep
Suggests:       bubblewrap
Suggests:       socat

%description
Claude Code is Anthropic's agentic coding tool. This package installs the
official self-contained binary. Updates come through the package manager,
the built-in updater is disabled.

%prep
echo 'b4867406bbf4053e627d466a46dde08b509962e4f0cd240deefc08ed440617d5  %{SOURCE0}' | sha256sum -c -

echo '728158fd1037143fad6907e8fa34804177e598b7326519503fe83cafdef849e6  %{SOURCE1}' | sha256sum -c -
cp %{SOURCE1} LICENSE

%install
install -Dm0755 %{SOURCE0} %{buildroot}/opt/claude-code/bin/claude
install -d %{buildroot}%{_bindir}
cat > %{buildroot}%{_bindir}/claude << 'WRAPPER'
#!/bin/sh
export DISABLE_UPDATES=1
export DISABLE_INSTALLATION_CHECKS=1
exec /opt/claude-code/bin/claude "$@"
WRAPPER
chmod 0755 %{buildroot}%{_bindir}/claude

%files
%license LICENSE
/opt/claude-code
%{_bindir}/claude

%changelog
* Wed Dec 30 2026 Malte Kiefer - 2.1.358-2
- Ship the license

* Thu Dec 24 2026 Malte Kiefer - 2.1.358-1
- Initial packaging
