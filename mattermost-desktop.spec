# Mattermost Desktop for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
%global         __provides_exclude_from ^/opt/Mattermost/.*$
%global         __requires_exclude_from ^/opt/Mattermost/.*$

Name:           mattermost-desktop
Version:        6.4.3
Release:        1%{?dist}
Summary:        Mattermost desktop client
License:        Apache-2.0
URL:            https://mattermost.com

Source0:        https://releases.mattermost.com/desktop/%{version}/mattermost-desktop-%{version}-linux-x86_64.rpm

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
Requires:       libsecret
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
Desktop client for Mattermost team messaging, repackaged from the upstream RPM.

%prep
echo '79580c064de7d1588612a66636e10cd0374d10fd9a8dc102bb0f55ffca6e3e22  %{SOURCE0}' | sha256sum -c -
rpm2cpio %{SOURCE0} | cpio -idm --quiet
cp opt/Mattermost/LICENSE.txt opt/Mattermost/LICENSE.electron.txt opt/Mattermost/NOTICE.txt .

%build
# Prebuilt, nothing to compile.

%install
cp -a usr opt %{buildroot}/
# Upstream ships world-writable files
chmod -R go-w %{buildroot}/opt %{buildroot}/usr
# Chromium sandbox helper
chmod 4755 %{buildroot}/opt/Mattermost/chrome-sandbox
mkdir -p %{buildroot}%{_bindir}
ln -s /opt/Mattermost/com.Mattermost.Desktop %{buildroot}%{_bindir}/mattermost-desktop

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE.txt LICENSE.electron.txt NOTICE.txt
%{_bindir}/mattermost-desktop
/opt/Mattermost
%{_datadir}/applications/com.Mattermost.Desktop.desktop
%{_datadir}/icons/hicolor/*/apps/com.Mattermost.Desktop.png

%changelog
* Tue Dec 29 2026 Malte Kiefer - 6.4.3-1
- Initial packaging
