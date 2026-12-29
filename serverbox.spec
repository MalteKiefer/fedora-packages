# serverbox for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private: do not provide them, do not require them
%global         __provides_exclude_from ^/opt/serverbox/.*$
%global         __requires_exclude ^(libapp|libayatana-appindicator3|libayatana-ido3-0\.4|libayatana-indicator3|libcnativeapi|libdartjni|libdbusmenu-glib|libdbusmenu-gtk3|libdesktop_drop_plugin|libdynamic_color_plugin|libfile_selector_linux_plugin|libfl_lib_ffi|libfl_pi_llm|libfl_tty|libflutter_linux_gtk|libflutter_secure_storage_linux_plugin|libjvm|librage_ffi|libsbm_ffi|libserverbox_tsnet|libsqlite3mc|liburl_launcher_linux_plugin)\.so

Name:           serverbox
Version:        1.0.2304
Release:        1%{?dist}
Summary:        Server monitoring and management with SSH and SFTP
License:        AGPL-3.0-only
URL:            https://github.com/lollipopkit/ServerBox

Source0:        https://github.com/lollipopkit/ServerBox/releases/download/v%{version}/ServerBox_v%{version}_x86_64.rpm#/%{name}-%{version}.rpm

ExclusiveArch:  x86_64

BuildRequires:  rpm
BuildRequires:  tar

Requires:       hicolor-icon-theme
# Flutter loads OpenGL ES at runtime
Requires:       libGLESv2.so.2()(64bit)
Requires:       xdg-utils
Requires:       libatomic.so.1()(64bit)
Requires:       libepoxy.so.0()(64bit)
Requires:       libgtk-3.so.0()(64bit)
Requires:       libsecret-1.so.0()(64bit)

%description
ServerBox monitors and manages servers over SSH, repackaged from the upstream
RPM.

%prep
echo '00016e9a69a55986d940cb5ce8664db4d08c58c98827fb0929640a380eac1d4f  %{SOURCE0}' | sha256sum -c -
rm -rf root payload.tar
mkdir root
# rpm2archive also reads payloads that rpm2cpio cannot convert
rpm2archive - <%{SOURCE0} >payload.tar
tar -xf payload.tar -C root
mv root/usr/share/licenses/serverbox/LICENSE .
rm -r root/usr/share/licenses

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
%{_bindir}/serverbox
/opt/serverbox
%{_datadir}/applications/tech.lolli.toolbox.desktop
%{_datadir}/icons/hicolor/*/apps/*
%{_datadir}/metainfo/tech.lolli.toolbox.metainfo.xml

%changelog
* Tue Dec 29 2026 Malte Kiefer - 1.0.2304-1
- Initial packaging
