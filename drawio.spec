# drawio for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private
%global         __provides_exclude_from ^/opt/drawio.*$
%global         __requires_exclude_from ^/opt/drawio.*$

Name:           drawio
Version:        33.0.9
Release:        2%{?dist}
Summary:        Diagram editor
License:        GPL-3.0-only
URL:            https://www.drawio.com

Source0:        https://github.com/jgraph/drawio-desktop/releases/download/v%{version}/drawio-x86_64-%{version}.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/jgraph/drawio-desktop/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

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
Conflicts:      draw.io

%description
draw.io is a diagram editor that works offline.
Repackaged from the upstream RPM.

%prep
echo 'c67f68992d54d3b49c8915db97f39f476d15f5c921cc0a9581ee0b95e5647501  %{SOURCE0}' | sha256sum -c -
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
ln -s /opt/drawio/drawio %{buildroot}%{_bindir}/drawio
# Without these files electron-updater cannot install the vendor package as root
rm "%{buildroot}/opt/drawio/resources/package-type"

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%posttrans
[ -e %{_bindir}/drawio ] || ln -sf /opt/drawio/drawio %{_bindir}/drawio || :

%files
%license LICENSE
%{_bindir}/drawio
/opt/drawio
%{_datadir}/applications/drawio.desktop
%{_datadir}/icons/hicolor/*/apps/*
%{_datadir}/mime/packages/drawio.xml

%changelog
* Wed Dec 30 2026 Malte Kiefer - 33.0.9-2
- Disable the built-in updater, updates come from this repository
- Keep the command when switching from the vendor package
- Conflict with the vendor package

* Tue Dec 29 2026 Malte Kiefer - 33.0.9-1
- Initial packaging
