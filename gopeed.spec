# gopeed for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private: do not provide them, do not require them
%global         __provides_exclude_from ^/opt/gopeed/.*$
%global         __requires_exclude ^(libapp|libdartjni|libdesktop_drop_plugin|libdesktop_multi_window_plugin|libflutter_linux_gtk|libgopeed|libgtk_plugin|libjvm|libopen_dir_linux_plugin|libscreen_retriever_linux_plugin|libtray_manager_plugin|liburi_content_plugin|liburl_launcher_linux_plugin|libwindow_manager_plugin)\.so

Name:           gopeed
Version:        2.1.0
Release:        1%{?dist}
Summary:        Download manager for HTTP, BitTorrent and magnet links
License:        GPL-3.0-only
URL:            https://gopeed.com

Source0:        https://github.com/GopeedLab/gopeed/releases/download/v%{version}/Gopeed-v%{version}-linux-amd64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/GopeedLab/gopeed/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  rpm
BuildRequires:  tar

Requires:       hicolor-icon-theme
# Flutter loads OpenGL ES at runtime
Requires:       libGLESv2.so.2()(64bit)
Requires:       libatk-1.0.so.0()(64bit)
Requires:       libayatana-appindicator3.so.1()(64bit)
Requires:       libayatana-ido3-0.4.so.0()(64bit)
Requires:       libayatana-indicator3.so.7()(64bit)
Requires:       libcairo-gobject.so.2()(64bit)
Requires:       libcairo.so.2()(64bit)
Requires:       libdbusmenu-glib.so.4()(64bit)
Requires:       libepoxy.so.0()(64bit)
Requires:       libfontconfig.so.1()(64bit)
Requires:       libgdk-3.so.0()(64bit)
Requires:       libgdk_pixbuf-2.0.so.0()(64bit)
Requires:       libgio-2.0.so.0()(64bit)
Requires:       libglib-2.0.so.0()(64bit)
Requires:       libgobject-2.0.so.0()(64bit)
Requires:       libgtk-3.so.0()(64bit)
Requires:       libharfbuzz.so.0()(64bit)
Requires:       libjavascriptcoregtk-4.1.so.0()(64bit)
Requires:       libpango-1.0.so.0()(64bit)
Requires:       libpangocairo-1.0.so.0()(64bit)
Requires:       libsoup-3.0.so.0()(64bit)
Requires:       libwebkit2gtk-4.1.so.0()(64bit)

%description
Gopeed is a download manager, repackaged from the upstream RPM.

%prep
echo 'f820e842716bc276447a1b4c46fe9ce0b94469c7ad2dadeaff1136df6c846a67  %{SOURCE0}' | sha256sum -c -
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
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE
%{_bindir}/gopeed
/opt/gopeed
%{_datadir}/applications/gopeed.desktop
%{_datadir}/icons/hicolor/*/apps/*

%changelog
* Fri Jan 01 2027 Malte Kiefer - 2.1.0-1
- Update to 2.1.0

* Tue Dec 29 2026 Malte Kiefer - 2.0.0-1
- Initial packaging
