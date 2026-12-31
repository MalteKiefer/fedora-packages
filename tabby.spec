# Tabby for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
%global         __provides_exclude_from ^/opt/Tabby/.*$
%global         __requires_exclude_from ^/opt/Tabby/.*$

Name:           tabby
Version:        1.0.238
Release:        2%{?dist}
Summary:        Terminal with SSH and serial client
License:        MIT
URL:            https://tabby.sh

Source0:        https://github.com/Eugeny/tabby/releases/download/v%{version}/tabby-%{version}-linux-x64.rpm
Source1:        https://raw.githubusercontent.com/Eugeny/tabby/v%{version}/LICENSE#/tabby-%{version}.LICENSE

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
Conflicts:      tabby-terminal

%description
Tabby is a terminal emulator with an SSH, Telnet and serial client.
Repackaged from the upstream RPM.

%prep
echo 'd5027a5f905edf40aaf1fd42ef5015abfaffbd96f5825b3622ef352dfc3136b3  %{SOURCE0}' | sha256sum -c -
echo 'ac295694b9f56e90dce3cf58313ed891d0bd9178adec02d8503a0c07d9d34c68  %{SOURCE1}' | sha256sum -c -
rpm2cpio %{SOURCE0} | cpio -idm --quiet
cp %{SOURCE1} LICENSE

%build
# Prebuilt, nothing to compile.

%install
cp -a usr opt %{buildroot}/
chmod -R go-w %{buildroot}/opt %{buildroot}/usr
mkdir -p %{buildroot}%{_bindir}
ln -s /opt/Tabby/tabby %{buildroot}%{_bindir}/tabby

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%posttrans
[ -e %{_bindir}/tabby ] || ln -sf /opt/Tabby/tabby %{_bindir}/tabby || :

%files
%license LICENSE
%{_bindir}/tabby
/opt/Tabby
%{_datadir}/applications/tabby.desktop
%{_datadir}/icons/hicolor/*/apps/tabby.png

%changelog
* Wed Dec 30 2026 Malte Kiefer - 1.0.238-2
- Conflict with the vendor package
- Keep the command when switching from the vendor package

* Sun Dec 27 2026 Malte Kiefer - 1.0.238-1
- Initial packaging
