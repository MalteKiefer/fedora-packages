# ente-cli for Fedora (COPR), repack of the official binary

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}

Name:           ente-cli
Version:        0.4.10
Release:        2%{?dist}
Summary:        Command line client for Ente
License:        AGPL-3.0-only
URL:            https://ente.io

Source0:        https://github.com/ente/ente/releases/download/ente-cli-v%{version}/ente-cli-v%{version}-linux-amd64.tar.gz#/%{name}-%{version}.tar.gz
Source1:        https://raw.githubusercontent.com/ente/ente/ente-cli-v%{version}/LICENSE#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  tar

%description
Exports and manages Ente data from the terminal. The command is ente-cli.
Installs the upstream release binary.

%prep
echo '1accf5456a75bad899ea0229b14e80d47a8680e86762c6376eba6dfc484e1cc8  %{SOURCE0}' | sha256sum -c -
echo '0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0  %{SOURCE1}' | sha256sum -c -
tar -xf %{SOURCE0}
cp %{SOURCE1} LICENSE

%build
# Prebuilt, nothing to compile.

%install
install -Dm0755 ente %{buildroot}%{_bindir}/ente-cli

%files
%license LICENSE
%{_bindir}/ente-cli

%changelog
* Wed Dec 30 2026 Malte Kiefer - 0.4.10-2
- Follow the upstream move to the ente organisation

* Wed Dec 30 2026 Malte Kiefer - 0.4.10-1
- Initial packaging
