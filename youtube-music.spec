# youtube-music for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private
%global         __provides_exclude_from ^/opt/YouTube.*$
%global         __requires_exclude_from ^/opt/YouTube.*$

Name:           youtube-music
Version:        3.12.1
Release:        2%{?dist}
Summary:        YouTube Music desktop client with plugins
License:        MIT
URL:            https://github.com/pear-devs/pear-desktop

Source0:        https://github.com/pear-devs/pear-desktop/releases/download/v%{version}/youtube-music-%{version}.x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/pear-devs/pear-desktop/v%{version}/license#/%{name}-%{version}.LICENSE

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
Pear Desktop, formerly YouTube Music, is a desktop client for YouTube Music.
Repackaged from the upstream RPM.

%prep
echo '74de7dc6c6ace128a111b76a38b50d01e939b01e54a21296b5df8ff606653c52  %{SOURCE0}' | sha256sum -c -
echo 'abc6a246b20c0106c9bbe9c31e65f10f5e2b2d28d7a72349b4f5095e86c22524  %{SOURCE1}' | sha256sum -c -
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
ln -s "/opt/YouTube Music/youtube-music" %{buildroot}%{_bindir}/youtube-music
# Without these files electron-updater cannot install the vendor package as root
rm "%{buildroot}/opt/YouTube Music/resources/package-type"

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%posttrans
[ -e %{_bindir}/youtube-music ] || ln -sf "/opt/YouTube Music/youtube-music" %{_bindir}/youtube-music || :

%files
%license LICENSE
%{_bindir}/youtube-music
"/opt/YouTube Music"
%{_datadir}/applications/com.github.th-ch.youtube-music.desktop
%{_datadir}/icons/hicolor/*/apps/*

%changelog
* Wed Dec 30 2026 Malte Kiefer - 3.12.1-2
- Disable the built-in updater, updates come from this repository
- Keep the command when switching from the vendor package

* Tue Dec 29 2026 Malte Kiefer - 3.12.1-1
- Initial packaging
