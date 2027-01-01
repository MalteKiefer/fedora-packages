# throne for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private: do not provide them, do not require them
%global         __provides_exclude_from ^/opt/Throne/.*$
%global         __requires_exclude ^(libQt6Core|libQt6DBus|libQt6Gui|libQt6Network|libQt6Svg|libQt6WaylandClient|libQt6Widgets|libQt6WlShellIntegration|libQt6XcbQpa|libadwaita|libbradient|libcomposeplatforminputcontextplugin|libfullscreen-shell-v1|libibusplatforminputcontextplugin|libivi-shell|libjvm|libqcertonlybackend|libqgif|libqgtk3|libqico|libqjpeg|libqopensslbackend|libqsvg|libqsvgicon|libqt-shell|libqwayland|libqxcb|libqxdgdesktopportal|libwl-shell-plugin|libxcb-cursor|libxcb-util|libxdg-shell)\.so

Name:           throne
Version:        1.5.1
Release:        1%{?dist}
Summary:        Proxy configuration manager based on sing-box
License:        GPL-3.0-or-later
URL:            https://throneproj.github.io

Source0:        https://github.com/throneproj/Throne/releases/download/%{version}/Throne-%{version}-fedora-amd64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/throneproj/Throne/%{version}/LICENSE#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  rpm
BuildRequires:  tar
BuildRequires:  systemd-rpm-macros

Requires:       hicolor-icon-theme
Requires:       ca-certificates
Requires:       desktop-file-utils
Requires:       libEGL.so.1()(64bit)
Requires:       libGL.so.1()(64bit)
Requires:       libGLX.so.0()(64bit)
Requires:       libOpenGL.so.0()(64bit)
Requires:       libX11-xcb.so.1()(64bit)
Requires:       libX11.so.6()(64bit)
Requires:       libdbus-1.so.3()(64bit)
Requires:       libfontconfig.so.1()(64bit)
Requires:       libfreetype.so.6()(64bit)
Requires:       libglib-2.0.so.0()(64bit)
Requires:       libgthread-2.0.so.0()(64bit)
Requires:       libwayland-client.so.0()(64bit)
Requires:       libwayland-cursor.so.0()(64bit)
Requires:       libxcb-icccm.so.4()(64bit)
Requires:       libxcb-image.so.0()(64bit)
Requires:       libxcb-keysyms.so.1()(64bit)
Requires:       libxcb-randr.so.0()(64bit)
Requires:       libxcb-render-util.so.0()(64bit)
Requires:       libxcb-render.so.0()(64bit)
Requires:       libxcb-shape.so.0()(64bit)
Requires:       libxcb-shm.so.0()(64bit)
Requires:       libxcb-sync.so.1()(64bit)
Requires:       libxcb-xfixes.so.0()(64bit)
Requires:       libxcb-xkb.so.1()(64bit)
Requires:       libxcb.so.1()(64bit)
Requires:       libxkbcommon-x11.so.0()(64bit)
Requires:       libxkbcommon.so.0()(64bit)
Requires:       libz.so.1()(64bit)

%description
Throne is a Qt based proxy configuration manager with sing-box as backend,
repackaged from the upstream RPM. It includes a headless service and thronectl.

%prep
echo '1cb98d06a947327b33c71a3539038a7913f356f44e20b4e93e583c92d8dc24e4  %{SOURCE0}' | sha256sum -c -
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

%post
%systemd_post throne.service throne-web.service
update-desktop-database %{_datadir}/applications &>/dev/null || :

%preun
%systemd_preun throne.service throne-web.service

%postun
%systemd_postun_with_restart throne.service throne-web.service
update-desktop-database %{_datadir}/applications &>/dev/null || :

%files
%license LICENSE
%dir %{_sysconfdir}/throne
%config(noreplace) %{_sysconfdir}/throne/*.env
%{_bindir}/thronectl
/opt/Throne
%{_unitdir}/throne.service
%{_unitdir}/throne-web.service
%{_datadir}/applications/Throne.desktop

%changelog
* Fri Jan 01 2027 Malte Kiefer - 1.5.1-1
- Update to 1.5.1

* Tue Dec 29 2026 Malte Kiefer - 1.5.0-1
- Update to 1.5.0

* Tue Dec 29 2026 Malte Kiefer - 1.4.7-1
- Initial packaging
