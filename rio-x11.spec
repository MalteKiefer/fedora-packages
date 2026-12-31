# Rio, X11 build, for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}

Name:           rio-x11
Version:        0.6.1
Release:        2%{?dist}
Summary:        Hardware-accelerated terminal emulator, X11 build
License:        MIT
URL:            https://rioterm.com

Source0:        https://github.com/raphamorim/rio/releases/download/v%{version}/rioterm-%{version}-1.x86_64_x11.rpm
Source1:        https://raw.githubusercontent.com/raphamorim/rio/v%{version}/LICENSE#/rio-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  cpio
BuildRequires:  rpm

Requires:       hicolor-icon-theme
Requires:       ncurses-term
Requires:       libvulkan.so.1()(64bit)
Requires:       libX11.so.6()(64bit)
Requires:       libX11-xcb.so.1()(64bit)
Requires:       libXi.so.6()(64bit)
Requires:       libxkbcommon-x11.so.0()(64bit)
Requires:       libxkbcommon.so.0()(64bit)
Conflicts:      python3-rasterio
# Same command, one of the two
Conflicts:      rio
Conflicts:      rioterm

%description
Rio is a terminal emulator rendering on the GPU. This is the X11 build, it replaces the
Wayland build in the rio package.
Repackaged from the upstream RPM.

%prep
echo 'a3cb6bccdff49a293529f30428b764528d4b669f3034f51755dae69d22f6a3f7  %{SOURCE0}' | sha256sum -c -
echo '3e963e8031b64dfbb1c3559c87f8fab3d7a8a8331308f7cdeb8ad4478c43e654  %{SOURCE1}' | sha256sum -c -
rpm2cpio %{SOURCE0} | cpio -idm --quiet
cp %{SOURCE1} LICENSE

%build
# Prebuilt, nothing to compile.

%install
rm -rf usr/lib/.build-id
# ncurses-term owns the rio entries
rm -rf usr/share/terminfo
cp -a usr %{buildroot}/

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE
%{_bindir}/rio
%{_datadir}/applications/rio.desktop
%{_datadir}/icons/hicolor/scalable/apps/rio.svg

%changelog
* Thu Dec 31 2026 Malte Kiefer - 0.6.1-2
- Conflict with the vendor package

* Thu Dec 31 2026 Malte Kiefer - 0.6.1-1
- Initial packaging
