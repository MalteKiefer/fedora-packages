# siyuan for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private
%global         __provides_exclude_from ^/opt/SiYuan.*$
%global         __requires_exclude_from ^/opt/SiYuan.*$

Name:           siyuan
Version:        3.9.1
Release:        2%{?dist}
Summary:        Personal knowledge base and note taking app
License:        AGPL-3.0-or-later
URL:            https://b3log.org/siyuan

Source0:        https://github.com/siyuan-note/siyuan/releases/download/v%{version}/siyuan-%{version}-linux.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/siyuan-note/siyuan/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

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
Conflicts:      SiYuan

%description
SiYuan is a privacy first note taking app that stores data locally.
Repackaged from the upstream RPM.

%prep
echo '5751bf3e03a50106bea72082591a7121151d2adf3a1820e7baa6e3e58c11f428  %{SOURCE0}' | sha256sum -c -
echo '4df3c306dddaaf4baffdff5ca820cc679ac8cd6dc263c6a74517783e42fa7a3b  %{SOURCE1}' | sha256sum -c -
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
ln -s /opt/SiYuan/siyuan %{buildroot}%{_bindir}/siyuan

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :
update-mime-database %{_datadir}/mime &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :
update-mime-database %{_datadir}/mime &>/dev/null || :

%posttrans
[ -e %{_bindir}/siyuan ] || ln -sf /opt/SiYuan/siyuan %{_bindir}/siyuan || :

%files
%license LICENSE
%{_bindir}/siyuan
/opt/SiYuan
%{_datadir}/applications/org.b3log.siyuan.desktop
%{_datadir}/icons/hicolor/*/apps/*
%{_datadir}/mime/packages/siyuan.xml

%changelog
* Wed Dec 30 2026 Malte Kiefer - 3.9.1-2
- Keep the command when switching from the vendor package
- Conflict with the vendor package
- Correct the license tag

* Wed Dec 30 2026 Malte Kiefer - 3.9.1-1
- Initial packaging
