# localsend for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private: do not provide them, do not require them
%global         __provides_exclude_from ^/usr/share/localsend_app/.*$
%global         __requires_exclude ^(libapp|libdesktop_drop_plugin|libdynamic_color_plugin|libfile_selector_linux_plugin|libflutter_linux_gtk|libgtk_plugin|libjvm|libopen_file_linux_plugin|libpasteboard_plugin|librust_lib_localsend_app|libscreen_retriever_linux_plugin|libsystem_date_time_format_plugin|libtray_manager_plugin|liburi_content_plugin|liburl_launcher_linux_plugin|libwindow_manager_plugin|libyaru_window_linux_plugin)\.so

Name:           localsend
Version:        1.19.1
Release:        2%{?dist}
Summary:        Send files to nearby devices over the local network
License:        Apache-2.0
URL:            https://localsend.org

Source0:        https://github.com/localsend/localsend/releases/download/v%{version}/LocalSend-%{version}-linux-x86-64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/localsend/localsend/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  rpm
BuildRequires:  tar

Requires:       hicolor-icon-theme
# Flutter loads OpenGL ES at runtime
Requires:       libGLESv2.so.2()(64bit)
Requires:       libappindicator-gtk3
Requires:       xdg-user-dirs
Requires:       libappindicator3.so.1()(64bit)
Requires:       libatk-1.0.so.0()(64bit)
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
Requires:       libpango-1.0.so.0()(64bit)
Requires:       libpangocairo-1.0.so.0()(64bit)
Requires:       libz.so.1()(64bit)
Conflicts:      localsend_app

%description
LocalSend shares files and messages with nearby devices without a server,
repackaged from the upstream RPM. The command is localsend_app.

%prep
echo 'ce972dd8044437a3f88f3832babdf8a30eac219ee6d7aebd7fcb27a2be8ba606  %{SOURCE0}' | sha256sum -c -
echo '38514afa30358fc21ef37551f3119b27d820427ece3c6f0ae014c7e47338c087  %{SOURCE1}' | sha256sum -c -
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
%{_bindir}/localsend_app
/usr/share/localsend_app
%{_datadir}/applications/org.localsend.localsend_app.desktop
%{_datadir}/pixmaps/localsend_app.png

%changelog
* Thu Dec 31 2026 Malte Kiefer - 1.19.1-2
- Conflict with the vendor package

* Tue Dec 29 2026 Malte Kiefer - 1.19.1-1
- Initial packaging
