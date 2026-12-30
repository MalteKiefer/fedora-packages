# mongodb-compass for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private
%global         __provides_exclude_from ^/usr/lib/mongodb-compass.*$
%global         __requires_exclude_from ^/usr/lib/mongodb-compass.*$

Name:           mongodb-compass
Version:        1.55.0
Release:        1%{?dist}
Summary:        Graphical interface for MongoDB
License:        SSPL-1.0
URL:            https://www.mongodb.com/products/compass

Source0:        https://github.com/mongodb-js/compass/releases/download/v%{version}/mongodb-compass-%{version}.x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/mongodb-js/compass/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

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
Requires:       gnome-keyring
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
Requires:       systemd-libs
Requires:       xdg-utils

%description
MongoDB Compass browses and queries MongoDB databases.
Repackaged from the upstream RPM.

%prep
echo '80424a74f69353ce241ecf8e14c276df931406e08b82cb29fb675bf15322f7e5  %{SOURCE0}' | sha256sum -c -
echo '64e78cfa6b743aff0bd0ede03c72067d5ea8ca4791f6ca5aab729351b611904f  %{SOURCE1}' | sha256sum -c -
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
%{_bindir}/mongodb-compass
%{_prefix}/lib/mongodb-compass
%{_datadir}/applications/mongodb-compass.desktop
%{_datadir}/pixmaps/mongodb-compass.png
%{_docdir}/mongodb-compass

%changelog
* Wed Dec 30 2026 Malte Kiefer - 1.55.0-1
- Initial packaging
