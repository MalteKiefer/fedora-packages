# Proton Meet for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
%global         __provides_exclude_from ^/usr/lib/proton-meet/.*$
%global         __requires_exclude_from ^/usr/lib/proton-meet/.*$

Name:           proton-meet
Version:        1.0.15
Release:        2%{?dist}
Summary:        Proton Meet video conferencing client
License:        GPL-3.0-or-later AND MIT
URL:            https://proton.me/meet

Source0:        https://proton.me/download/meet/linux/%{version}/ProtonMeet-desktop.rpm#/proton-meet-%{version}.rpm
Source1:        https://raw.githubusercontent.com/ProtonMail/WebClients/6d8a9dcfc929a7f366c34b64fb71d13b9a29700e/LICENSE#/%{name}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  cpio
BuildRequires:  rpm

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
Proton Meet is the end-to-end encrypted video conferencing app from Proton,
repackaged from the upstream RPM.

%prep
echo '8953eaf7bdb93448b2f66fc3f1f487a6ac2775261b3564967b98b8f9b04f29a0  %{SOURCE0}' | sha256sum -c -
rpm2cpio %{SOURCE0} | cpio -idm --quiet
cp "usr/lib/proton-meet/LICENSE" LICENSE.electron
echo '1b3782ccad7b8614100cda30d3faf42fc39f2e97932908c543005053b654ca68  %{SOURCE1}' | sha256sum -c -
cp %{SOURCE1} LICENSE

%build
# Prebuilt, nothing to compile.

%install
cp -a usr %{buildroot}/
# Chromium sandbox helper
chmod 4755 %{buildroot}/usr/lib/proton-meet/chrome-sandbox

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE LICENSE.electron
%{_bindir}/proton-meet
/usr/lib/proton-meet
%{_datadir}/applications/proton-meet.desktop
%{_datadir}/icons/hicolor/*/apps/proton-meet.*
%{_datadir}/doc/proton-meet

%changelog
* Wed Dec 30 2026 Malte Kiefer - 1.0.15-2
- Ship the license of the application

* Sun Dec 27 2026 Malte Kiefer - 1.0.15-1
- Initial packaging
