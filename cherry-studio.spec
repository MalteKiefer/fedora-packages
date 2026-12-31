# cherry-studio for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private
%global         __provides_exclude_from ^/opt/Cherry.*$
%global         __requires_exclude_from ^/opt/Cherry.*$

Name:           cherry-studio
Version:        2.2.12
Release:        2%{?dist}
Summary:        Desktop client for several AI model providers
License:        AGPL-3.0-only
URL:            https://cherryai.com

Source0:        https://github.com/CherryHQ/cherry-studio/releases/download/v%{version}/Cherry-Studio-%{version}-linux-x64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/CherryHQ/cherry-studio/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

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
# The text selection module of the app reads input devices
Requires:       libevdev
# The bundled sandbox SDK links OpenSSL 3, not installed by default on Fedora 45
Requires:       libcrypto.so.3()(64bit)
Requires:       libssl.so.3()(64bit)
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
Conflicts:      CherryStudio

%description
Cherry Studio is a chat and agent client for several AI model providers.
Repackaged from the upstream RPM.

%prep
echo '7a1a07191a7ae4c4d77e553e6cf9cf6b9352d65ae3e5bf84ae762a44fc111496  %{SOURCE0}' | sha256sum -c -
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
ln -s "/opt/Cherry Studio/CherryStudio" %{buildroot}%{_bindir}/CherryStudio
# Without these files electron-updater cannot install the vendor package as root
rm "%{buildroot}/opt/Cherry Studio/resources/package-type"

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%posttrans
[ -e %{_bindir}/CherryStudio ] || ln -sf "/opt/Cherry Studio/CherryStudio" %{_bindir}/CherryStudio || :

%files
%license LICENSE
%{_bindir}/CherryStudio
"/opt/Cherry Studio"
%{_datadir}/applications/CherryStudio.desktop
%{_datadir}/icons/hicolor/*/apps/*

%changelog
* Wed Dec 30 2026 Malte Kiefer - 2.2.12-2
- Disable the built-in updater, updates come from this repository
- Keep the command when switching from the vendor package
- Conflict with the vendor package

* Tue Dec 29 2026 Malte Kiefer - 2.2.12-1
- Initial packaging
