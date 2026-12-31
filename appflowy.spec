# appflowy for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private: do not provide them, do not require them
%global         __provides_exclude_from ^/usr/lib/AppFlowy/.*$
%global         __requires_exclude ^(libFLAC|libOpenCL|libSDL2\-2\.0|libX11\-xcb|libXss|libXv|libXxf86vm|libacl|libaom|libapp|libapp_links_linux_plugin|libapparmor|libarchive|libasound|libass|libasyncns|libaudioplayers_linux_plugin|libavc1394|libavcodec|libavdevice|libavfilter|libavformat|libavutil|libbitsdojo_window_linux_plugin|libblas|libbluray|libbs2b|libbsd|libbz2|libcaca|libcdio|libcdio_cdda|libcdio_paranoia|libchromaprint|libcodec2|libcom_err|libcrypto|libdart_ffi|libdav1d|libdb\-5\.3|libdc1394|libdecor\-0|libdesktop_drop_plugin|libdvdnav|libdvdread|libfile_saver_plugin|libfile_selector_linux_plugin|libflite|libflite_cmu_us_awb|libflite_cmu_us_kal|libflite_cmu_us_kal16|libflite_cmu_us_rms|libflite_cmu_us_slt|libflite_cmulex|libflite_usenglish|libflowy_infra_ui_plugin|libflutter_linux_gtk|libgfortran|libgme|libgmp|libgnutls|libgomp|libgsm|libgssapi_krb5|libhogweed|libhotkey_manager_plugin|libicudata|libicuuc|libidn2|libiec61883|libirondash_engine_context_plugin|libjack|libjpeg|libjvm|libk5crypto|libkeyutils|libkrb5|libkrb5support|liblapack|liblcms2|liblilv\-0|liblua5\.2|libmd|libmedia_kit_libs_linux_plugin|libmedia_kit_video_plugin|libmfx|libmp3lame|libmpg123|libmpv|libmujs|libmysofa|libncursesw|libnettle|libnorm|libnuma|libogg|libopenal|libopenjp2|libopenmpt|libopus|libp11\-kit|libpdfium|libpgm\-5\.3|libplacebo|libpocketsphinx|libpostproc|libpulse|libpulsecommon\-15\.99|libquadmath|librabbitmq|libraw1394|librom1394|librubberband|libsamplerate|libscreen_retriever_linux_plugin|libserd\-0|libshine|libsixel|libslang|libsnappy|libsndfile|libsndio|libsodium|libsord\-0|libsoxr|libspeex|libsphinxbase|libsratom\-0|libsrt\-gnutls|libssh\-gcrypt|libssl|libsuper_native_extensions|libsuper_native_extensions_plugin|libswresample|libswscale|libtasn1|libtheoradec|libtheoraenc|libtinfo|libtwolame|libuchardet|libudev|libudfread|libunistring|liburl_launcher_linux_plugin|libusb\-1\.0|libva|libva\-drm|libva\-wayland|libva\-x11|libvdpau|libvidstab|libvorbis|libvorbisenc|libvorbisfile|libvpx|libwebp|libwebpmux|libwindow_manager_plugin|libx264|libx265|libxcb\-shape|libxcb\-xfixes|libxml2|libxvidcore|libzimg|libzmq|libzvbi)\\.so

Name:           appflowy
Version:        0.16.0
Release:        3%{?dist}
Summary:        Notes, wikis and projects in one workspace
License:        AGPL-3.0-only
URL:            https://appflowy.com

Source0:        https://github.com/AppFlowy-IO/AppFlowy/releases/download/%{version}/AppFlowy-%{version}-linux-x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/AppFlowy-IO/AppFlowy/%{version}/LICENSE#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  rpm
BuildRequires:  tar

Requires:       hicolor-icon-theme
# Flutter loads OpenGL ES at runtime
Requires:       libGLESv2.so.2()(64bit)
Requires:       xdg-user-dirs
Requires:       xdg-utils
Conflicts:      AppFlowy

%description
AppFlowy is a workspace for notes, documents and tasks.
Repackaged from the upstream RPM.

%prep
echo '6610b2efcd98c7f0bc4523ac73db0c226a7c5d08495a8049d9e7dc20bae6e06d  %{SOURCE0}' | sha256sum -c -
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
mkdir -p %{buildroot}%{_bindir}
ln -s /usr/lib/AppFlowy/AppFlowy %{buildroot}%{_bindir}/appflowy
# The desktop file starts AppFlowy
ln -s /usr/lib/AppFlowy/AppFlowy %{buildroot}%{_bindir}/AppFlowy

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE
%{_bindir}/appflowy
%{_bindir}/AppFlowy
%{_prefix}/lib/AppFlowy
%{_datadir}/applications/AppFlowy.desktop
%{_datadir}/icons/hicolor/*/apps/*
%{_metainfodir}/io.appflowy.AppFlowy.metainfo.xml

%changelog
* Thu Dec 31 2026 Malte Kiefer - 0.16.0-3
- Conflict with the vendor package

* Wed Dec 30 2026 Malte Kiefer - 0.16.0-2
- Fix the menu entry

* Wed Dec 30 2026 Malte Kiefer - 0.16.0-1
- Initial packaging
