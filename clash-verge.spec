# clash-verge for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}

Name:           clash-verge
Version:        2.6.0
Release:        1%{?dist}
Summary:        Graphical proxy client based on Mihomo
License:        GPL-3.0-only
URL:            https://www.clashverge.dev

Source0:        https://github.com/clash-verge-rev/clash-verge-rev/releases/download/v%{version}/Clash.Verge-%{version}-1.x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/clash-verge-rev/clash-verge-rev/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  rpm
BuildRequires:  tar

Requires:       hicolor-icon-theme
Requires:       libayatana-appindicator-gtk3
Requires:       openssl

%description
Clash Verge Rev is a graphical proxy client for the Mihomo core.
Repackaged from the upstream RPM.

%prep
echo 'b288a51174198785c8b97f5589094a3a9dd53a75a473f56a4209c0954f856c0a  %{SOURCE0}' | sha256sum -c -
echo '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986  %{SOURCE1}' | sha256sum -c -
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

%preun
# The optional system service is installed from within the app
if [ $1 -eq 0 ]; then
    %{_bindir}/clash-verge-service-uninstall &>/dev/null || :
fi

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE
%{_bindir}/clash-verge
%{_bindir}/clash-verge-service
%{_bindir}/clash-verge-service-install
%{_bindir}/clash-verge-service-uninstall
%{_bindir}/verge-mihomo
%{_bindir}/verge-mihomo-alpha
"/usr/lib/Clash Verge"
"%{_datadir}/applications/Clash Verge.desktop"
%{_datadir}/icons/hicolor/*/apps/*

%changelog
* Tue Dec 29 2026 Malte Kiefer - 2.6.0-1
- Initial packaging
