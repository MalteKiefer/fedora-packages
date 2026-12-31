# gitify for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private
%global         __provides_exclude_from ^/opt/Gitify.*$
%global         __requires_exclude_from ^/opt/Gitify.*$

Name:           gitify
Version:        8.4.0
Release:        2%{?dist}
Summary:        GitHub notifications in the system tray
License:        MIT
URL:            https://gitify.io

Source0:        https://github.com/gitify-app/gitify/releases/download/v%{version}/gitify-%{version}.x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/gitify-app/gitify/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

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
Gitify shows GitHub notifications on the desktop.
Repackaged from the upstream RPM.

%prep
echo '789d86a669838c045dc0f4e434ab46e83773a172e43a7fedecc9f394030f98e3  %{SOURCE0}' | sha256sum -c -
echo 'e3583a920d79b28287ca8bf4b021c6cbeba746a75073c0c68b0aa64ff0b38961  %{SOURCE1}' | sha256sum -c -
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
ln -s /opt/Gitify/gitify %{buildroot}%{_bindir}/gitify
touch %{buildroot}/opt/Gitify/resources/disable-auto-updates
rm %{buildroot}/opt/Gitify/resources/package-type

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%posttrans
[ -e %{_bindir}/gitify ] || ln -sf /opt/Gitify/gitify %{_bindir}/gitify || :

%files
%license LICENSE
%{_bindir}/gitify
/opt/Gitify
%{_datadir}/applications/gitify.desktop
%{_datadir}/icons/hicolor/*/apps/*

%changelog
* Wed Dec 30 2026 Malte Kiefer - 8.4.0-2
- Disable the built-in updater, updates come from this repository
- Keep the command when switching from the vendor package

* Wed Dec 30 2026 Malte Kiefer - 8.4.0-1
- Initial packaging
