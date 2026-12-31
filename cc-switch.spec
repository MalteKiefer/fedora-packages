# cc-switch for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}

Name:           cc-switch
Version:        4.0.67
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
echo '6e1aa581b684663efa2e6e43d796b109d03992684bd94dab8805b3bd47f00e2f  %{SOURCE0}' | sha256sum -c -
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
# The built-in updater installs the vendor RPM as root. Replacements keep the length.
# The fallback is an old manifest, so the app reports no update instead of an error.
bin=%{buildroot}%{_bindir}/cc-switch
grep -qaF "https://dl.ccswitch.io/latest.json" "$bin"
LC_ALL=C sed -i "s|https://dl\.ccswitch\.io/latest\.json|https://ccswit.invalid/latest.json|g" "$bin"
if grep -qaF "https://dl.ccswitch.io/latest.json" "$bin"; then exit 1; fi
grep -qaF "releases/latest/download/latest.json" "$bin"
LC_ALL=C sed -i "s|releases/latest/download/latest\.json|releases/download/v4.0.0/latest.json|g" "$bin"
if grep -qaF "releases/latest/download/latest.json" "$bin"; then exit 1; fi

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
* Thu Dec 31 2026 Malte Kiefer - 4.0.67-1
- Update to 4.0.67

* Thu Dec 31 2026 Malte Kiefer - 4.0.66-2
- Disable the built-in updater, it installed the vendor RPM over this package

* Thu Dec 31 2026 Malte Kiefer - 4.0.66-1
- Update to 4.0.66

* Wed Dec 30 2026 Malte Kiefer - 4.0.65-1
- Initial packaging
