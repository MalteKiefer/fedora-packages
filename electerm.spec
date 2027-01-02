# electerm for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private
%global         __provides_exclude_from ^/opt/electerm.*$
%global         __requires_exclude_from ^/opt/electerm.*$

Name:           electerm
Version:        8.0.6
Release:        1%{?dist}
Summary:        Terminal with SSH, SFTP and serial client
License:        MIT
URL:            https://electerm.html5beta.com

Source0:        https://github.com/electerm/electerm/releases/download/v%{version}/electerm-%{version}-linux-x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/electerm/electerm/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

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

%description
electerm is a terminal, SSH, SFTP, telnet, RDP and VNC client.
Repackaged from the upstream RPM.

%prep
echo '7361836fd2a79dd07f31497491303daabcd7ccaf93416522501ac24f034ebd86  %{SOURCE0}' | sha256sum -c -
echo 'a9b7ccf11bec7796b217a7575d3324c16613a46bfc899e72ec2c11da28d0991e  %{SOURCE1}' | sha256sum -c -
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
ln -s /opt/electerm/electerm %{buildroot}%{_bindir}/electerm
# 'skip-upgrade-check' is upstream's opt-out. Both strings are 35 bytes, asar offsets stay valid
asar=%{buildroot}/opt/electerm/resources/app.asar
[ "$(grep -aoF "module.exports = 'linux-x86_64.rpm'" "$asar" | wc -l)" -eq 1 ]
LC_ALL=C sed -i "s/module\.exports = 'linux-x86_64\.rpm'/module.exports='skip-upgrade-check'/" "$asar"

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :
update-mime-database %{_datadir}/mime &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :
update-mime-database %{_datadir}/mime &>/dev/null || :

%posttrans
[ -e %{_bindir}/electerm ] || ln -sf /opt/electerm/electerm %{_bindir}/electerm || :

%files
%license LICENSE
%{_bindir}/electerm
/opt/electerm
%{_datadir}/applications/electerm.desktop
%{_datadir}/icons/hicolor/*/apps/*
%{_datadir}/mime/packages/electerm.xml

%changelog
* Sat Jan 02 2027 Malte Kiefer - 8.0.6-1
- Update to 8.0.6

* Wed Dec 30 2026 Malte Kiefer - 7.0.6-2
- Disable the built-in updater, updates come from this repository
- Keep the command when switching from the vendor package

* Wed Dec 30 2026 Malte Kiefer - 7.0.6-1
- Initial packaging
