# Rio for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}

Name:           rio
Version:        0.6.1
Release:        3%{?dist}
Summary:        Hardware-accelerated terminal emulator
License:        MIT
URL:            https://rioterm.com

Source0:        https://github.com/raphamorim/rio/releases/download/v%{version}/rioterm-%{version}-1.x86_64_wayland.rpm
Source1:        https://raw.githubusercontent.com/raphamorim/rio/v%{version}/LICENSE#/rio-%{version}.LICENSE
Source2:        https://github.com/raphamorim/rio/releases/download/v%{version}/rioterm-%{version}-1.x86_64_x11.rpm

ExclusiveArch:  x86_64

BuildRequires:  cpio
BuildRequires:  rpm

Requires:       hicolor-icon-theme
Requires:       ncurses-term
Requires:       libvulkan.so.1()(64bit)
Requires:       libwayland-client.so.0()(64bit)
Requires:       libxkbcommon.so.0()(64bit)
Conflicts:      python3-rasterio

%description
Rio is a terminal emulator rendering on the GPU. This is the Wayland build.
Repackaged from the upstream RPM.

%package x11
Summary:        Hardware-accelerated terminal emulator, X11 build
Requires:       hicolor-icon-theme
Requires:       ncurses-term
Requires:       libvulkan.so.1()(64bit)
Requires:       libX11.so.6()(64bit)
Requires:       libX11-xcb.so.1()(64bit)
Requires:       libXi.so.6()(64bit)
Requires:       libxkbcommon.so.0()(64bit)
Requires:       libxkbcommon-x11.so.0()(64bit)

%description x11
Rio is a terminal emulator rendering on the GPU. This is the X11 build, its
command is rio-x11. It can be installed next to the Wayland build.
Repackaged from the upstream RPM.

%prep
echo 'ad440934dcf34b4676406293e8e251f2e87f964513bc221bb26e25cd52eb9c09  %{SOURCE0}' | sha256sum -c -
echo '3e963e8031b64dfbb1c3559c87f8fab3d7a8a8331308f7cdeb8ad4478c43e654  %{SOURCE1}' | sha256sum -c -
rpm2cpio %{SOURCE0} | cpio -idm --quiet
echo 'a3cb6bccdff49a293529f30428b764528d4b669f3034f51755dae69d22f6a3f7  %{SOURCE2}' | sha256sum -c -
mkdir x11
rpm2cpio %{SOURCE2} | (cd x11 && cpio -idm --quiet)
cp %{SOURCE1} LICENSE

%build
# Prebuilt, nothing to compile.

%install
rm -rf usr/lib/.build-id
# ncurses-term owns the rio entries
rm -rf usr/share/terminfo
cp -a usr %{buildroot}/
# The X11 build, renamed so that both can be installed
install -Dm0755 x11/usr/bin/rio %{buildroot}%{_bindir}/rio-x11
sed -e 's/^\(TryExec\|Exec\)=rio$/\1=rio-x11/' -e 's/^Icon=rio$/Icon=rio-x11/' -e 's/^Name=Rio$/Name=Rio (X11)/' \
  x11/usr/share/applications/rio.desktop > %{buildroot}%{_datadir}/applications/rio-x11.desktop
install -Dm0644 x11/usr/share/icons/hicolor/scalable/apps/rio.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/rio-x11.svg

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%post x11
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun x11
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files x11
%license LICENSE
%{_bindir}/rio-x11
%{_datadir}/applications/rio-x11.desktop
%{_datadir}/icons/hicolor/scalable/apps/rio-x11.svg

%files
%license LICENSE
%{_bindir}/rio
%{_datadir}/applications/rio.desktop
%{_datadir}/icons/hicolor/scalable/apps/rio.svg

%changelog
* Thu Dec 31 2026 Malte Kiefer - 0.6.1-3
- Add the X11 build as rio-x11

* Wed Dec 30 2026 Malte Kiefer - 0.6.1-2
- Drop the terminfo files ncurses-term owns
- Require the libraries loaded at runtime
- Conflict with python3-rasterio, both ship /usr/bin/rio

* Wed Dec 30 2026 Malte Kiefer - 0.6.1-1
- Update to 0.6.1

* Sun Dec 27 2026 Malte Kiefer - 0.6.0-1
- Initial packaging
