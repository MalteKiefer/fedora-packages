# Rio for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}

Name:           rio
Version:        0.6.0
Release:        1%{?dist}
Summary:        Hardware-accelerated terminal emulator
License:        MIT
URL:            https://rioterm.com

Source0:        https://github.com/raphamorim/rio/releases/download/v%{version}/rioterm-%{version}-1.x86_64_wayland.rpm
Source1:        https://raw.githubusercontent.com/raphamorim/rio/v%{version}/LICENSE#/rio-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  cpio
BuildRequires:  rpm

Requires:       hicolor-icon-theme

%description
Rio is a terminal emulator rendering on the GPU. This is the Wayland build.
Repackaged from the upstream RPM.

%prep
echo 'e562157841fd92bb11bd5bdb1b934b6efeb813d850cefe22cf3de369b5dee5ec  %{SOURCE0}' | sha256sum -c -
echo '3e963e8031b64dfbb1c3559c87f8fab3d7a8a8331308f7cdeb8ad4478c43e654  %{SOURCE1}' | sha256sum -c -
rpm2cpio %{SOURCE0} | cpio -idm --quiet
cp %{SOURCE1} LICENSE

%build
# Prebuilt, nothing to compile.

%install
rm -rf usr/lib/.build-id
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
%{_datadir}/terminfo/r/*

%changelog
* Sun Dec 27 2026 Malte Kiefer - 0.6.0-1
- Initial packaging
