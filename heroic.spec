# heroic for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private
%global         __provides_exclude_from ^/opt/Heroic.*$
%global         __requires_exclude_from ^/opt/Heroic.*$

Name:           heroic
Version:        2.22.4
Release:        1%{?dist}
Summary:        Launcher for Epic, GOG and Amazon games
License:        GPL-3.0-only
URL:            https://heroicgameslauncher.com

Source0:        https://github.com/Heroic-Games-Launcher/HeroicGamesLauncher/releases/download/v%{version}/Heroic-%{version}-linux-x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/Heroic-Games-Launcher/HeroicGamesLauncher/v%{version}/COPYING#/%{name}-%{version}.LICENSE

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
Heroic Games Launcher installs and starts games from Epic, GOG and Amazon.
Repackaged from the upstream RPM.

%prep
echo '18627a88654a727f298c0342fc803cc783e27f467a097fc2b0db7ba1391dd16b  %{SOURCE0}' | sha256sum -c -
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
mkdir -p %{buildroot}%{_bindir}
ln -s /opt/Heroic/heroic %{buildroot}%{_bindir}/heroic

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE
%{_bindir}/heroic
/opt/Heroic
%{_datadir}/applications/heroic.desktop
%{_datadir}/icons/hicolor/*/apps/*

%changelog
* Tue Dec 29 2026 Malte Kiefer - 2.22.4-1
- Initial packaging
