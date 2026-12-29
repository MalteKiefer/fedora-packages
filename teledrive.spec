# teledrive for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private: do not provide them, do not require them
%global         __provides_exclude_from ^/opt/teledrive/.*$
%global         __requires_exclude ^(libapplauncher|libawt|libawt_headless|libawt_xawt|libfontmanager|libfreetype|libinstrument|libjava|libjavajpeg|libjawt|libjimage|libjli|libjsig|libjsound|libjvm|liblcms|libmlib_image|libnet|libnio|libprefs|libsimdsort|libskiko-linux-x64|libsplashscreen|libsyslookup|libverify|libzip)\.so

Name:           teledrive
Version:        1.8.1
Release:        1%{?dist}
Summary:        Use a private Telegram channel as cloud drive
License:        Apache-2.0
URL:            https://github.com/Mahmud0808/TeleDrive

Source0:        https://github.com/Mahmud0808/TeleDrive/releases/download/v%{version}/teledrive-%{version}.x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/Mahmud0808/TeleDrive/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  rpm
BuildRequires:  tar

Requires:       hicolor-icon-theme
Requires:       vlc-libs
Requires:       vlc-plugin-ffmpeg
Requires:       vlc-plugins-base
Requires:       vlc-plugins-video-out
Requires:       xdg-utils
Requires:       libcrypto.so.3()(64bit)
Requires:       libssl.so.3()(64bit)
Requires:       libz.so.1()(64bit)

%description
TeleDrive stores files in a private Telegram channel, repackaged from the
upstream RPM.

%prep
echo '39f338b5e8e9533c0c4cefd6c60f1131c6a279a2063dbbaae70d7f5e1f64ae22  %{SOURCE0}' | sha256sum -c -
echo '1f4c8e9e96a96f20b8d8cf582f189f829631ed45033ea2b01dad0204f42cd8d9  %{SOURCE1}' | sha256sum -c -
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
mkdir -p %{buildroot}%{_bindir} %{buildroot}%{_datadir}/applications
ln -s /opt/teledrive/bin/TeleDrive %{buildroot}%{_bindir}/teledrive
cp %{buildroot}/opt/teledrive/lib/teledrive-TeleDrive.desktop %{buildroot}%{_datadir}/applications/teledrive.desktop

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE
/opt/teledrive
%{_bindir}/teledrive
%{_datadir}/applications/teledrive.desktop

%changelog
* Tue Dec 29 2026 Malte Kiefer - 1.8.1-1
- Initial packaging
