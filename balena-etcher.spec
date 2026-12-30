# balena-etcher for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private
%global         __provides_exclude_from ^/usr/lib/balena-etcher.*$
%global         __requires_exclude_from ^/usr/lib/balena-etcher.*$

Name:           balena-etcher
Version:        2.1.12
Release:        1%{?dist}
Summary:        Write OS images to USB drives and SD cards
License:        Apache-2.0
URL:            https://etcher.balena.io

Source0:        https://github.com/balena-io/etcher/releases/download/v%{version}/balena-etcher-%{version}-1.x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/balena-io/etcher/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  rpm
BuildRequires:  tar

Requires:       alsa-lib
Requires:       at-spi2-core
Requires:       cairo
Requires:       cups-libs
Requires:       dbus-libs
Requires:       expat
Requires:       glib2
Requires:       gtk3
Requires:       hicolor-icon-theme
Requires:       libdrm
Requires:       libnotify
Requires:       libsecret
Requires:       libX11
Requires:       libxcb
Requires:       libXcomposite
Requires:       libXdamage
Requires:       libXext
Requires:       libXfixes
Requires:       libxkbcommon
Requires:       libXrandr
Requires:       libXScrnSaver
Requires:       libXtst
Requires:       mesa-libgbm
Requires:       nspr
Requires:       nss
Requires:       pango
Requires:       polkit
Requires:       systemd-libs
Requires:       util-linux
Requires:       xdg-utils

%description
balenaEtcher writes OS images to removable drives.
Repackaged from the upstream RPM.

%prep
echo '4a842aee3d1130a85da4c893d2e298c5e00ab10b4b078222965e7a0dccdcabd0  %{SOURCE0}' | sha256sum -c -
echo '39445b459f86621683f9731fb6a7d070819dc379840e8ef52f62bb1c68942291  %{SOURCE1}' | sha256sum -c -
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
# Upstream ships links into its build directory
rm %{buildroot}%{_prefix}/lib/balena-etcher/balena-etcher %{buildroot}%{_prefix}/lib/balena-etcher/balenaEtcher

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE
%{_bindir}/balena-etcher
%{_prefix}/lib/balena-etcher
%{_datadir}/applications/balena-etcher.desktop
%{_datadir}/pixmaps/balena-etcher.png
%{_docdir}/balena-etcher

%changelog
* Wed Dec 30 2026 Malte Kiefer - 2.1.12-1
- Initial packaging
