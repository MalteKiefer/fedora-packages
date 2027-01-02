# Motty for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}

Name:           motty
Version:        0.5.25
Release:        1%{?dist}
Summary:        SSH client with terminal, SFTP and port forwarding
License:        Apache-2.0
URL:            https://motty.page

Source0:        https://github.com/t8y2/motty/releases/download/v%{version}/motty-%{version}-1.x86_64.rpm
Source1:        https://raw.githubusercontent.com/t8y2/motty/v%{version}/LICENSE#/motty-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  cpio
BuildRequires:  rpm

Requires:       hicolor-icon-theme
# Loaded at runtime, so not found by the automatic dependency generator
Requires:       alsa-lib
Requires:       cairo
Requires:       fontconfig
Requires:       gtk3
Requires:       krb5-libs
Requires:       libXcursor
Requires:       libxcb
Requires:       pango
Requires:       vulkan-loader
Requires:       xcb-util-cursor
# The window needs a Vulkan driver, Mesa covers machines without a vendor one
Recommends:     mesa-vulkan-drivers

%description
Motty is an SSH, SFTP, VNC and RDP client with port forwarding in one native
window, repackaged from the upstream RPM.

%prep
echo '1724e4301332ebf5a0154dbe000497b9802e87c0b8fc853cbb68c559e1129d15  %{SOURCE0}' | sha256sum -c -
echo 'cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30  %{SOURCE1}' | sha256sum -c -
rpm2cpio %{SOURCE0} | cpio -idm --quiet
cp %{SOURCE1} LICENSE

%build
# Prebuilt, nothing to compile.

%install
cp -a usr %{buildroot}/
# Outside of /usr/bin the built-in updater sees no system package it could replace
mkdir -p %{buildroot}%{_libexecdir}
mv %{buildroot}%{_bindir}/motty %{buildroot}%{_libexecdir}/motty
ln -s %{_libexecdir}/motty %{buildroot}%{_bindir}/motty

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :
update-mime-database %{_datadir}/mime &>/dev/null || :
%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :
update-mime-database %{_datadir}/mime &>/dev/null || :

%files
%license LICENSE
%{_bindir}/motty
%{_libexecdir}/motty
%{_datadir}/applications/dev.motty.app.desktop
%{_datadir}/icons/hicolor/*/apps/motty.png
%{_datadir}/mime/packages/dev.motty.app.xml

%changelog
* Sat Jan 02 2027 Malte Kiefer - 0.5.25-1
- Update to 0.5.25

* Fri Jan 01 2027 Malte Kiefer - 0.5.24-1
- Update to 0.5.24

* Thu Dec 31 2026 Malte Kiefer - 0.5.23-1
- Update to 0.5.23

* Thu Dec 31 2026 Malte Kiefer - 0.5.21-1
- Update to 0.5.21

* Wed Dec 30 2026 Malte Kiefer - 0.5.20-2
- Disable the built-in updater, updates come from this repository

* Wed Dec 30 2026 Malte Kiefer - 0.5.20-1
- Update to 0.5.20

* Tue Dec 29 2026 Malte Kiefer - 0.5.19-1
- Update to 0.5.19

* Tue Dec 29 2026 Malte Kiefer - 0.5.17-1
- Update to 0.5.17

* Tue Dec 29 2026 Malte Kiefer - 0.5.16-1
- Initial packaging
