# Wave Terminal for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
%global         __provides_exclude_from ^/opt/Wave/.*$
%global         __requires_exclude_from ^/opt/Wave/.*$

Name:           waveterm
Version:        0.14.5
Release:        2%{?dist}
Summary:        Terminal with inline previews and editor
License:        Apache-2.0
URL:            https://waveterm.dev

Source0:        https://github.com/wavetermdev/waveterm/releases/download/v%{version}/waveterm-linux-x86_64-%{version}.rpm
Source1:        https://raw.githubusercontent.com/wavetermdev/waveterm/v%{version}/LICENSE#/waveterm-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  cpio
BuildRequires:  rpm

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
Wave is a terminal that shows files, previews and web pages next to the shell.
Repackaged from the upstream RPM.

%prep
echo 'fea2046df8deb8c19ade09f22a3e3faa392b000d60c30b8849e2fb18f27a21d0  %{SOURCE0}' | sha256sum -c -
echo '2961c11688c782253260f3094ef85163871b9bcef1cfc21f8e0650170c736828  %{SOURCE1}' | sha256sum -c -
rpm2cpio %{SOURCE0} | cpio -idm --quiet
cp %{SOURCE1} LICENSE

%build
# Prebuilt, nothing to compile.

%install
cp -a usr opt %{buildroot}/
chmod -R go-w %{buildroot}/opt %{buildroot}/usr
mkdir -p %{buildroot}%{_bindir}
ln -s /opt/Wave/waveterm %{buildroot}%{_bindir}/waveterm
# Without these files electron-updater cannot install the vendor package as root
rm "%{buildroot}/opt/Wave/resources/package-type" "%{buildroot}/opt/Wave/resources/app-update.yml"

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE
%{_bindir}/waveterm
/opt/Wave
%{_datadir}/applications/waveterm.desktop
%{_datadir}/icons/hicolor/*/apps/waveterm.png

%changelog
* Wed Dec 30 2026 Malte Kiefer - 0.14.5-2
- Disable the built-in updater, updates come from this repository

* Sun Dec 27 2026 Malte Kiefer - 0.14.5-1
- Initial packaging
