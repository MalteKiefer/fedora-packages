# anytype for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private
%global         __provides_exclude_from ^/opt/Anytype.*$
%global         __requires_exclude_from ^/opt/Anytype.*$

Name:           anytype
Version:        0.58.0
Release:        2%{?dist}
Summary:        Local-first notes and knowledge base
License:        LicenseRef-Any-Source-Available-1.0
URL:            https://anytype.io

Source0:        https://github.com/anyproto/anytype-ts/releases/download/v%{version}/anytype-%{version}.x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/anyproto/anytype-ts/v%{version}/LICENSE.md#/%{name}-%{version}.LICENSE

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
Requires:       systemd-libs
Requires:       xdg-utils

%description
Anytype is a local-first, end-to-end encrypted knowledge base.
Repackaged from the upstream RPM.

%prep
echo '566c8864f17fad89bb4d1332a1e4774cce38e2d1b72cfc5f120aaf543775e2bb  %{SOURCE0}' | sha256sum -c -
echo 'daad9eb95adc6262b07115ba2cf87cd4c64acaca4b45d48e0fd3b15a72a31dc1  %{SOURCE1}' | sha256sum -c -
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
mkdir -p %{buildroot}%{_bindir}
ln -s /opt/Anytype/anytype %{buildroot}%{_bindir}/anytype
# Without these files electron-updater cannot install the vendor package as root
rm "%{buildroot}/opt/Anytype/resources/package-type"

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%posttrans
[ -e %{_bindir}/anytype ] || ln -sf /opt/Anytype/anytype %{_bindir}/anytype || :

%files
%license LICENSE
%{_bindir}/anytype
/opt/Anytype
%{_datadir}/applications/anytype.desktop
%{_datadir}/icons/hicolor/*/apps/*

%changelog
* Wed Dec 30 2026 Malte Kiefer - 0.58.0-2
- Disable the built-in updater, updates come from this repository
- Keep the command when switching from the vendor package

* Tue Dec 29 2026 Malte Kiefer - 0.58.0-1
- Initial packaging
