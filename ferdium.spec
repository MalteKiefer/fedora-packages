# ferdium for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private
%global         __provides_exclude_from ^/opt/Ferdium.*$
%global         __requires_exclude_from ^/opt/Ferdium.*$

Name:           ferdium
Version:        7.2.3
Release:        2%{?dist}
Summary:        All your messaging services in one window
License:        Apache-2.0
URL:            https://ferdium.org

Source0:        https://github.com/ferdium/ferdium-app/releases/download/v%{version}/Ferdium-linux-%{version}-x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/ferdium/ferdium-app/v%{version}/LICENSE.md#/%{name}-%{version}.LICENSE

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
Ferdium combines web based messaging services in one application.
Repackaged from the upstream RPM.

%prep
echo '93adb66f551bb4b0fbd4dbf9b295bed40e3fd5464ea3058bbb2dc768c9010c5a  %{SOURCE0}' | sha256sum -c -
echo 'd8cce85684984a168ed6d7a4513b7a27b3471a8f0d1efabc1f58faf556c73ac0  %{SOURCE1}' | sha256sum -c -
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
ln -s /opt/Ferdium/ferdium %{buildroot}%{_bindir}/ferdium
# Without these files electron-updater cannot install the vendor package as root
rm "%{buildroot}/opt/Ferdium/resources/package-type"

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%posttrans
[ -e %{_bindir}/ferdium ] || ln -sf /opt/Ferdium/ferdium %{_bindir}/ferdium || :

%files
%license LICENSE
%{_bindir}/ferdium
/opt/Ferdium
%{_datadir}/applications/ferdium.desktop
%{_datadir}/icons/hicolor/*/apps/*

%changelog
* Wed Dec 30 2026 Malte Kiefer - 7.2.3-2
- Disable the built-in updater, updates come from this repository
- Keep the command when switching from the vendor package

* Tue Dec 29 2026 Malte Kiefer - 7.2.3-1
- Initial packaging
