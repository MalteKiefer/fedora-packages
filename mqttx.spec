# mqttx for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private
%global         __provides_exclude_from ^/opt/MQTTX.*$
%global         __requires_exclude_from ^/opt/MQTTX.*$

Name:           mqttx
Version:        1.14.1
Release:        2%{?dist}
Summary:        MQTT 5.0 desktop client
License:        Apache-2.0
URL:            https://mqttx.app

Source0:        https://github.com/emqx/MQTTX/releases/download/v%{version}/MQTTX-%{version}.x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/emqx/MQTTX/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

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
Conflicts:      MQTTX

%description
MQTTX is a desktop client for MQTT brokers.
Repackaged from the upstream RPM.

%prep
echo '3b81fd458b43ec9044d64e9cb4f200d7a54224f539972e7f0ff8f9357ab3b2db  %{SOURCE0}' | sha256sum -c -
echo 'c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4  %{SOURCE1}' | sha256sum -c -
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
ln -s /opt/MQTTX/mqttx %{buildroot}%{_bindir}/mqttx

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%posttrans
[ -e %{_bindir}/mqttx ] || ln -sf /opt/MQTTX/mqttx %{_bindir}/mqttx || :

%files
%license LICENSE
%{_bindir}/mqttx
/opt/MQTTX
%{_datadir}/applications/mqttx.desktop
%{_datadir}/icons/hicolor/*/apps/*

%changelog
* Thu Dec 31 2026 Malte Kiefer - 1.14.1-2
- Conflict with the vendor package, restore the command after replacing it

* Wed Dec 30 2026 Malte Kiefer - 1.14.1-1
- Initial packaging
