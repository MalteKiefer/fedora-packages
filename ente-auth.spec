# ente-auth for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private: do not provide them, do not require them
%global         __provides_exclude_from ^/usr/share/enteauth/.*$
%global         __requires_exclude ^(libapp|libdartjni|libente_auth_frb|libfile_saver_plugin|libflutter_linux_gtk|libflutter_secure_storage_linux_plugin|libgtk_plugin|libjvm|liblocal_auth_linux_plugin|libscreen_retriever_linux_plugin|libsentry|libsodium|libsodium_libs_plugin|libsqlite3_flutter_libs_plugin|libtray_manager_plugin|liburl_launcher_linux_plugin|libwindow_manager_plugin)\.so|^libcurl\\.so\\.4\\(CURL_OPENSSL_4\\)

Name:           ente-auth
Version:        4.4.27
Release:        3%{?dist}
Summary:        End-to-end encrypted 2FA authenticator
License:        AGPL-3.0-only
URL:            https://ente.io/auth

Source0:        https://github.com/ente/ente/releases/download/auth-v%{version}/ente-auth-v%{version}-x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/ente/ente/auth-v%{version}/LICENSE#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  rpm
BuildRequires:  tar

Requires:       hicolor-icon-theme
# Flutter loads OpenGL ES at runtime
Requires:       libGLESv2.so.2()(64bit)
# libsentry is built on Ubuntu, Fedora's libcurl has no versioned symbols
Requires:       libcurl.so.4()(64bit)
Requires:       polkit
Requires:       sqlite-libs
Requires:       xdg-user-dirs
Conflicts:      enteauth

%description
Ente Auth stores and syncs one time password secrets. The command is enteauth.
Repackaged from the upstream RPM.

%prep
echo 'c8cd44086eb1b228651a3c6870f59c616eb8cebd65016bffe614d2117e6e5987  %{SOURCE0}' | sha256sum -c -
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

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE
%{_bindir}/enteauth
%{_datadir}/enteauth
%{_datadir}/applications/enteauth.desktop
%{_datadir}/pixmaps/io.ente.auth.png
%{_metainfodir}/enteauth.appdata.xml
%{_datadir}/polkit-1/actions/com.ente.auth.policy

%changelog
* Thu Dec 31 2026 Malte Kiefer - 4.4.27-3
- Conflict with the vendor package

* Wed Dec 30 2026 Malte Kiefer - 4.4.27-2
- Follow the upstream move to the ente organisation

* Wed Dec 30 2026 Malte Kiefer - 4.4.27-1
- Initial packaging
