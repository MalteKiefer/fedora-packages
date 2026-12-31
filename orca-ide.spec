# Orca for Fedora (COPR), repack of the official .rpm
# Named orca-ide like upstream: orca is the GNOME screen reader in Fedora

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
%global         __provides_exclude_from ^/opt/Orca/.*$
%global         __requires_exclude_from ^/opt/Orca/.*$

Name:           orca-ide
Version:        1.4.329
Release:        1%{?dist}
Summary:        IDE for running several coding agents in parallel
License:        MIT
URL:            https://orca.dev

Source0:        https://github.com/stablyai/orca/releases/download/v%{version}/orca-ide-%{version}.x86_64.rpm
Source1:        https://raw.githubusercontent.com/stablyai/orca/v%{version}/LICENSE#/orca-ide-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  cpio
BuildRequires:  rpm

Requires:       /usr/bin/dbus-send
Requires:       alsa-lib
Requires:       at-spi2-core
Requires:       gtk3
Requires:       hicolor-icon-theme
Requires:       libnotify
Requires:       libsecret
Requires:       libuuid
Requires:       libXScrnSaver
Requires:       libXtst
Requires:       mesa-libgbm
Requires:       nss
Requires:       python3
Requires:       python3-gobject
Requires:       vulkan-loader
Requires:       xclip
Requires:       xdg-utils
Requires:       xdotool
Requires:       xorg-x11-server-Xvfb

%description
Orca runs a fleet of coding agents with your own subscriptions, each in its
own git worktree. Repackaged from the upstream RPM.

%prep
echo '6086a2fe2a439593cd0bd7d709a2fb9a75092731ae592c2d5c0f8c101e346316  %{SOURCE0}' | sha256sum -c -
echo 'ff1b611f80580d49f4b97e93a97b24eb050b0671b26b8afe16341fab699112f3  %{SOURCE1}' | sha256sum -c -
rpm2cpio %{SOURCE0} | cpio -idm --quiet
cp %{SOURCE1} LICENSE
cp opt/Orca/LICENSE.electron.txt .

%build
# Prebuilt, nothing to compile.

%install
cp -a usr opt %{buildroot}/
# Nothing may be writable for other users
chmod -R go-w %{buildroot}/opt %{buildroot}/usr
# Chromium sandbox helper
chmod 4755 %{buildroot}/opt/Orca/chrome-sandbox
# The upstream install script creates this link
mkdir -p %{buildroot}%{_bindir}
ln -s /opt/Orca/resources/bin/orca-ide %{buildroot}%{_bindir}/orca-ide
# Without these files electron-updater cannot install the vendor package as root
rm "%{buildroot}/opt/Orca/resources/package-type"

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE LICENSE.electron.txt
%{_bindir}/orca-ide
/opt/Orca
%{_datadir}/applications/orca-ide.desktop
%{_datadir}/icons/hicolor/*/apps/orca-ide.png

%changelog
* Thu Dec 31 2026 Malte Kiefer - 1.4.329-1
- Update to 1.4.329

* Wed Dec 30 2026 Malte Kiefer - 1.4.328-2
- Disable the built-in updater, updates come from this repository

* Wed Dec 30 2026 Malte Kiefer - 1.4.328-1
- Update to 1.4.328

* Tue Dec 29 2026 Malte Kiefer - 1.4.327-1
- Update to 1.4.327

* Tue Dec 29 2026 Malte Kiefer - 1.4.326-1
- Initial packaging
