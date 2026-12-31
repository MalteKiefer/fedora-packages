# Aeri for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}

Name:           aeri
Version:        0.5.2
Release:        2%{?dist}
Summary:        Native YouTube Music desktop app
License:        GPL-3.0-only AND Apache-2.0
URL:            https://aerimusic.app

Source0:        https://github.com/grapedjuice/aeri/releases/download/v%{version}/aeri-%{version}-1.x86_64.rpm

ExclusiveArch:  x86_64

BuildRequires:  cpio
BuildRequires:  rpm

Requires:       gstreamer1-plugins-good%{?_isa}
Recommends:     /usr/bin/parec
Requires:       hicolor-icon-theme
# Loaded at runtime, same list as in the upstream RPM
Requires:       libEGL.so.1()(64bit)
Requires:       libasound.so.2()(64bit)
Requires:       libdbus-1.so.3()(64bit)
Requires:       libgtk-3.so.0()(64bit)
Requires:       libjavascriptcoregtk-4.1.so.0()(64bit)
Requires:       libsoup-3.0.so.0()(64bit)
Requires:       libwayland-client.so.0()(64bit)
Requires:       libwayland-egl.so.1()(64bit)
Requires:       libwebkit2gtk-4.1.so.0()(64bit)
Requires:       libxkbcommon-x11.so.0()(64bit)
Requires:       libxkbcommon.so.0()(64bit)
# Former name, still used by the command and the files
Provides:       ytm-rs = %{version}-%{release}
Conflicts:      ytm-rs

%description
Aeri is a YouTube Music desktop app written in Rust, repackaged from the
upstream RPM. It used to be called ytm-rs, which is still the command name.

%prep
echo 'fda4fee9f68aa5e495858718c702bc34d4c6bc76a78803c32fe7296a67431b93  %{SOURCE0}' | sha256sum -c -
rpm2cpio %{SOURCE0} | cpio -idm --quiet
cp usr/share/licenses/ytm-rs/LICENSE usr/share/licenses/ytm-rs/LICENSE-openssl.txt .
rm -r usr/share/licenses

%build
# Prebuilt, nothing to compile.

%install
cp -a usr %{buildroot}/

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :
%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE LICENSE-openssl.txt
%{_bindir}/ytm-rs
/usr/lib/ytm-rs
%{_datadir}/applications/ytm-rs.desktop
%{_datadir}/icons/hicolor/*/apps/ytm-rs.png

%changelog
* Wed Dec 30 2026 Malte Kiefer - 0.5.2-2
- Correct the license tag
- Recommend parec

* Wed Dec 30 2026 Malte Kiefer - 0.5.2-1
- Update to 0.5.2

* Tue Dec 29 2026 Malte Kiefer - 0.5.1-1
- Initial packaging
