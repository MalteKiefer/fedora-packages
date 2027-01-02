# hiddify for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private: do not provide them, do not require them
%global         __provides_exclude_from ^/usr/share/hiddify/.*$
%global         __requires_exclude ^(hiddify-core|libapp|libapp_links_linux_plugin|libdynamic_color_plugin|libflutter_linux_gtk|libgtk_plugin|libscreen_retriever_linux_plugin|libsentry|libsqlite3_flutter_libs_plugin|libtray_manager_plugin|liburl_launcher_linux_plugin|libwindow_manager_plugin)\.so|^libcurl\\.so\\.4\\(CURL_OPENSSL_4\\)

Name:           hiddify
Version:        6.5.0
Release:        1%{?dist}
Summary:        Proxy client based on sing-box
License:        LicenseRef-Hiddify-Extended-GPL-3.0
URL:            https://hiddify.com

Source0:        https://github.com/hiddify/hiddify-app/releases/download/v%{version}/Hiddify-rpm-x64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/hiddify/hiddify-app/v%{version}/LICENSE.md#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  rpm
BuildRequires:  tar

Requires:       hicolor-icon-theme
# Flutter loads OpenGL ES at runtime
Requires:       libGLESv2.so.2()(64bit)
# libsentry is built on Ubuntu, Fedora's libcurl has no versioned symbols
Requires:       libcurl.so.4()(64bit)
Requires:       polkit
Requires:       xdg-user-dirs

%description
Hiddify is a proxy client for several protocols.
Repackaged from the upstream RPM.

%prep
echo 'f2bbd6139c109ec8bee12c1c03509c81a96a8f8e6f8d78abd1d0f6b90df5dc7f  %{SOURCE0}' | sha256sum -c -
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
# The upstream package marks the icon as setuid and executable
chmod 0644 %{buildroot}%{_datadir}/pixmaps/hiddify.png
desktop=%{buildroot}%{_datadir}/applications/hiddify.desktop
grep -q '^StartupWMClass=' $desktop || sed -i '/^\[Desktop Entry\]/a StartupWMClass=app.hiddify.com' $desktop
grep -qx 'StartupWMClass=app.hiddify.com' $desktop

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%preun
if [ $1 -eq 0 ] && [ -f /etc/systemd/system/HiddifyAdminBG.service ]; then
    systemctl disable --now HiddifyAdminBG.service &>/dev/null || :
    rm -f /etc/systemd/system/HiddifyAdminBG.service
    rm -rf /var/lib/hiddify-admin-bgservice
    systemctl daemon-reload &>/dev/null || :
fi

%files
%license LICENSE
%{_bindir}/hiddify
%{_datadir}/hiddify
%{_datadir}/applications/hiddify.desktop
%{_datadir}/pixmaps/hiddify.png

%changelog
* Sat Jan 02 2027 Malte Kiefer - 6.5.0-1
- Update to 6.5.0

* Fri Jan 01 2027 Malte Kiefer - 6.4.0-1
- Update to 6.4.0

* Wed Dec 30 2026 Malte Kiefer - 5.9.15-2
- Remove the root service on uninstall
- Correct license tag and window class

* Wed Dec 30 2026 Malte Kiefer - 5.9.15-1
- Initial packaging
