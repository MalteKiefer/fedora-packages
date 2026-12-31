# kelivo for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private: do not provide them, do not require them
%global         __provides_exclude_from ^/opt/kelivo/.*$
%global         __requires_exclude ^(libapp|libaudioplayers_linux_plugin|libbitsdojo_window_linux_plugin|libdartjni|libdesktop_drop_plugin|libdynamic_color_plugin|libfile_selector_linux_plugin|libflutter_linux_gtk|libflutter_secure_storage_linux_plugin|libhotkey_manager_linux_plugin|libirondash_engine_context_plugin|libjvm|libonnxruntime|librecord_linux_plugin|librestart_app_plugin|libscreen_retriever_linux_plugin|libsherpa-onnx-c-api|libsodium|libsqlite3|libsuper_native_extensions|libsuper_native_extensions_plugin|libtray_manager_plugin|liburl_launcher_linux_plugin|libwindow_manager_plugin|libworkspace_file)\.so
%global         upstream_build 96

Name:           kelivo
Version:        1.3.11
Release:        3%{?dist}
Summary:        LLM chat client
License:        AGPL-3.0-only
URL:            https://github.com/Chevey339/kelivo

Source0:        https://github.com/Chevey339/kelivo/releases/download/v%{version}/Kelivo_linux_%{version}%%2B%{upstream_build}.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/Chevey339/kelivo/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  rpm
BuildRequires:  tar

Requires:       hicolor-icon-theme
# Flutter loads OpenGL ES at runtime
Requires:       libGLESv2.so.2()(64bit)
Requires:       /usr/bin/ffmpeg
Requires:       gstreamer1-plugins-base
Requires:       mesa-libGLU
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
Requires:       libgstapp-1.0.so.0()(64bit)
Requires:       libgstbase-1.0.so.0()(64bit)
Requires:       libgstreamer-1.0.so.0()(64bit)
Requires:       libgtk-3.so.0()(64bit)
Requires:       libharfbuzz.so.0()(64bit)
Requires:       libkeybinder-3.0.so.0()(64bit)
Requires:       libpango-1.0.so.0()(64bit)
Requires:       libpangocairo-1.0.so.0()(64bit)
Requires:       libsecret-1.so.0()(64bit)
Requires:       pulseaudio-utils
Requires:       gstreamer1-plugins-good

%description
Kelivo is a chat client for large language models, repackaged from the
upstream RPM.

%prep
echo 'a8b1957eefde9896103140d681cbc245a5841eb77a92cdca29d3094a093248e4  %{SOURCE0}' | sha256sum -c -
echo '8486a10c4393cee1c25392769ddd3b2d6c242d6ec7928e1414efff7dfb2f07ef  %{SOURCE1}' | sha256sum -c -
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
# Marker that makes the app download and open the vendor RPM
rm %{buildroot}/opt/kelivo/kelivo-package-format

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE
%{_bindir}/kelivo
/opt/kelivo
%{_datadir}/applications/com.psyche.kelivo.desktop
%{_datadir}/icons/hicolor/*/apps/*

%changelog
* Thu Dec 31 2026 Malte Kiefer - 1.3.11-3
- Disable the in-app installation of the vendor RPM
- Require gstreamer1-plugins-good

* Wed Dec 30 2026 Malte Kiefer - 1.3.11-2
- Require pulseaudio-utils

* Tue Dec 29 2026 Malte Kiefer - 1.3.11-1
- Initial packaging
