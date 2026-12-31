# ente-photos for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private
%global         __provides_exclude_from ^/opt/ente.*$
%global         __requires_exclude_from ^/opt/ente.*$

Name:           ente-photos
Version:        2.0.1
Release:        3%{?dist}
Summary:        End-to-end encrypted photo storage
License:        AGPL-3.0-only
URL:            https://ente.io

Source0:        https://github.com/ente/photos-desktop/releases/download/v%{version}/ente-%{version}-x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/ente/photos-desktop/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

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
Requires:       libuuid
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
Requires:       xz-libs
Requires:       zlib
Conflicts:      ente

%description
Desktop app of Ente Photos. The command is ente-photos.
Repackaged from the upstream RPM.

%prep
echo 'cc3ed4e3a466bcb2717fb22707141e0decdd9b270cba79d2b04904dfd06098ff  %{SOURCE0}' | sha256sum -c -
echo '0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0  %{SOURCE1}' | sha256sum -c -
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
ln -s /opt/ente/ente %{buildroot}%{_bindir}/ente-photos
# Without these files electron-updater cannot install the vendor package as root
rm "%{buildroot}/opt/ente/resources/package-type"

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE
%{_bindir}/ente-photos
/opt/ente
%{_datadir}/applications/ente.desktop
%{_datadir}/icons/hicolor/*/apps/*

%changelog
* Thu Dec 31 2026 Malte Kiefer - 2.0.1-3
- Conflict with the vendor package

* Wed Dec 30 2026 Malte Kiefer - 2.0.1-2
- Disable the built-in updater, updates come from this repository
- Follow the upstream move to the ente organisation

* Wed Dec 30 2026 Malte Kiefer - 2.0.1-1
- Initial packaging
