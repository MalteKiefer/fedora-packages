# Claude Desktop for Fedora (COPR), repack of the official .deb

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
%global         __provides_exclude_from ^/usr/lib/claude-desktop/.*$
%global         __requires_exclude_from ^/usr/lib/claude-desktop/.*$

Name:           claude-desktop
Version:        20.12914.0
Release:        1%{?dist}
Summary:        Claude AI desktop app
License:        LicenseRef-Anthropic-Proprietary
URL:            https://claude.com/download

Source0:        https://downloads.claude.ai/claude-desktop/apt/stable/pool/main/c/claude-desktop/claude-desktop_%{version}_amd64.deb

ExclusiveArch:  x86_64

BuildRequires:  binutils
BuildRequires:  tar
BuildRequires:  xz

Requires:       alsa-lib
Requires:       at-spi2-core
Requires:       cairo
Requires:       cups-libs
Requires:       dbus-libs
Requires:       expat
Requires:       glib2
Requires:       gtk3
Requires:       hicolor-icon-theme
Requires:       libcap-ng
Requires:       libdrm
Requires:       libnotify
Requires:       libseccomp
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
Requires:       libXtst
Requires:       mesa-libgbm
Requires:       nspr
Requires:       nss
Requires:       pango
Requires:       pipewire-libs
Requires:       systemd-libs
Requires:       xdg-desktop-portal
Requires:       xdg-utils

# Cowork runs its sandbox in a local virtual machine
Recommends:     bubblewrap
Recommends:     socat
Recommends:     openssh-clients
Recommends:     qemu-system-x86-core
Recommends:     edk2-ovmf
Recommends:     virtiofsd
Recommends:     libayatana-appindicator-gtk3

%description
Official Claude desktop application by Anthropic, repackaged from the
upstream Debian package. The apt repository setup of the .deb is not used.

%prep
echo 'eba23f1f2c15e93b358158a7f6a74507b865f77c7aabdd56d8d7aecab01f06ba  %{SOURCE0}' | sha256sum -c -
ar x %{SOURCE0}
tar -xf data.tar.xz

%build
# Prebuilt, nothing to compile.

%install
cp -a usr %{buildroot}/
rm -rf %{buildroot}%{_datadir}/lintian
# Chromium sandbox helper
chmod 4755 %{buildroot}/usr/lib/claude-desktop/chrome-sandbox

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license usr/share/doc/claude-desktop/copyright
/usr/lib/claude-desktop
%{_bindir}/claude-desktop
%{_datadir}/applications/com.anthropic.Claude.desktop
%{_datadir}/icons/hicolor/*/apps/claude-desktop.png
%{_datadir}/pixmaps/claude-desktop.png
%{_datadir}/doc/claude-desktop

%changelog
* Thu Dec 31 2026 Malte Kiefer - 20.12914.0-1
- Update to 20.12914.0

* Wed Dec 30 2026 Malte Kiefer - 20.10192.1-1
- Update to 20.10192.1

* Mon Dec 28 2026 Malte Kiefer - 20.3155.2-1
- Update to 20.3155.2

* Fri Dec 25 2026 Malte Kiefer - 20.3155.1-1
- Update to 20.3155.1

* Thu Dec 24 2026 Malte Kiefer - 19.56994.1-1
- Initial packaging
