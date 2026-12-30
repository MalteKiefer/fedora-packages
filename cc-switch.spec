# cc-switch for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}

Name:           cc-switch
Version:        4.0.65
Release:        1%{?dist}
Summary:        Configuration manager for AI coding tools
License:        MIT
URL:            https://github.com/farion1231/cc-switch

Source0:        https://github.com/farion1231/cc-switch/releases/download/v%{version}/CC-Switch-v%{version}-Linux-x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/farion1231/cc-switch/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  rpm
BuildRequires:  tar

Requires:       hicolor-icon-theme
# Tray icon, loaded at runtime
Requires:       libayatana-appindicator-gtk3

%description
CC Switch switches providers and settings of AI coding command line tools.
Repackaged from the upstream RPM.

%prep
echo '75882e610854e1787f9d030cfb195685ba8ab474d5018726fe845cee25bb947e  %{SOURCE0}' | sha256sum -c -
echo '912b6a597d10c43b40a0909349ed95b052b17efb6502b4898e1b35dafb896755  %{SOURCE1}' | sha256sum -c -
rm -rf root payload.tar
mkdir root
# rpm2archive also reads payloads that rpm2cpio cannot convert
rpm2archive - <%{SOURCE0} >payload.tar
tar -xf payload.tar -C root
cp %{SOURCE1} LICENSE

%build
# Prebuilt, nothing to compile.

%install
mkdir -p %{buildroot}
cp -a root/. %{buildroot}/
rm -rf %{buildroot}/usr/lib/.build-id
# Nothing may be writable for other users
chmod -R u+w,go-w %{buildroot}

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE
%{_bindir}/cc-switch
%{_datadir}/applications/cc-switch.desktop
%{_datadir}/icons/hicolor/*/apps/*

%changelog
* Wed Dec 30 2026 Malte Kiefer - 4.0.65-1
- Initial packaging
