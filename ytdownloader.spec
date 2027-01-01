# ytdownloader for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private
%global         __provides_exclude_from ^/opt/YTDownloader.*$
%global         __requires_exclude_from ^/opt/YTDownloader.*$

Name:           ytdownloader
Version:        5.0.0
Release:        1%{?dist}
Summary:        Download videos and audio from many sites
License:        GPL-3.0-only
URL:            https://ytdn.netlify.app

Source0:        https://github.com/aandrew-me/ytDownloader/releases/download/v%{version}/YTDownloader_Linux.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/aandrew-me/ytDownloader/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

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
Requires:       libuuid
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

%description
ytDownloader is a graphical front end for yt-dlp.
Repackaged from the upstream RPM.

%prep
echo 'f2f9bb877ad7442c35db6f703a8a139e2c85ca4b59722aacacd3d6d134b2752b  %{SOURCE0}' | sha256sum -c -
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
ln -s /opt/YTDownloader/ytdownloader %{buildroot}%{_bindir}/ytdownloader

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%posttrans
[ -e %{_bindir}/ytdownloader ] || ln -sf /opt/YTDownloader/ytdownloader %{_bindir}/ytdownloader || :

%files
%license LICENSE
%{_bindir}/ytdownloader
/opt/YTDownloader
%{_datadir}/applications/ytdownloader.desktop
%{_datadir}/icons/hicolor/*/apps/*

%changelog
* Fri Jan 01 2027 Malte Kiefer - 5.0.0-1
- Update to 5.0.0

* Wed Dec 30 2026 Malte Kiefer - 4.3.0-2
- Keep the command when switching from the vendor package

* Wed Dec 30 2026 Malte Kiefer - 4.3.0-1
- Initial packaging
