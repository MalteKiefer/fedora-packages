# inso for Fedora (COPR), repack of the official binary

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}

Name:           inso
Version:        13.5.0
Release:        1%{?dist}
Summary:        Command line tool of the Insomnia API client
License:        Apache-2.0
URL:            https://insomnia.rest

Source0:        https://github.com/Kong/insomnia/releases/download/core@%{version}/inso-linux-x64-%{version}.tar.xz#/%{name}-%{version}.tar.xz
Source1:        https://raw.githubusercontent.com/Kong/insomnia/core@%{version}/LICENSE#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  tar

%description
Inso runs Insomnia requests, tests and linting from the terminal.
Installs the upstream release binary.

%prep
echo '08d58d30b7fe046ff6a41f60bace308df71a2532e193c5a165dc4557fca5d5e2  %{SOURCE0}' | sha256sum -c -
echo '4197d1eeea274289901dc8b68e16f538ceb535ce1ff592f6895c0a7439908ca2  %{SOURCE1}' | sha256sum -c -
tar -xf %{SOURCE0}
cp %{SOURCE1} LICENSE

%build
# Prebuilt, nothing to compile.

%install
install -Dm0755 inso %{buildroot}%{_bindir}/inso

%files
%license LICENSE
%{_bindir}/inso

%changelog
* Wed Dec 30 2026 Malte Kiefer - 13.5.0-1
- Initial packaging
