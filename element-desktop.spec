# Element Desktop for Fedora (COPR), repack of the official .deb

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
%global         __provides_exclude_from ^/opt/Element/.*$
%global         __requires_exclude_from ^/opt/Element/.*$

Name:           element-desktop
Version:        1.12.38
Release:        1%{?dist}
Summary:        Matrix collaboration client
License:        AGPL-3.0-only OR GPL-3.0-only
URL:            https://element.io

Source0:        https://packages.element.io/debian/pool/main/e/element-desktop/element-desktop_%{version}_amd64.deb
Source1:        https://raw.githubusercontent.com/element-hq/element-web/v%{version}/LICENSE-AGPL-3.0#/element-%{version}.AGPL
Source2:        https://raw.githubusercontent.com/element-hq/element-web/v%{version}/LICENSE-GPL-3.0#/element-%{version}.GPL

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
Requires:       libdrm
Requires:       libnotify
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
Requires:       libXScrnSaver
Requires:       libXtst
Requires:       mesa-libgbm
Requires:       nspr
Requires:       nss
Requires:       pango
Requires:       systemd-libs
Requires:       xdg-utils

%description
Element is a Matrix based chat and collaboration client, repackaged from the
official Debian package of its developer. The apt repository is not used.

%prep
echo 'c2e855f604044a69fba961700031051dd7052e7bad41ecb40d31c56c91ff1583  %{SOURCE0}' | sha256sum -c -
echo '5132c7f0475b02c8107a2e0f0363e70423c62d2664ab927e76193226e5e05905  %{SOURCE1}' | sha256sum -c -
echo '8b1ba204bb69a0ade2bfcf65ef294a920f6bb361b317dba43c7ef29d96332b9b  %{SOURCE2}' | sha256sum -c -
ar x %{SOURCE0}
tar -xf data.tar.xz
cp %{SOURCE1} LICENSE-AGPL-3.0
cp %{SOURCE2} LICENSE-GPL-3.0

%build
# Prebuilt, nothing to compile.

%install
cp -a opt usr %{buildroot}/
mkdir -p %{buildroot}%{_bindir}
ln -s /opt/Element/element-desktop %{buildroot}%{_bindir}/element-desktop
# Chromium sandbox helper
chmod 4755 %{buildroot}/opt/Element/chrome-sandbox

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE-AGPL-3.0 LICENSE-GPL-3.0
/opt/Element
%{_bindir}/element-desktop
%{_datadir}/applications/element-desktop.desktop
%{_datadir}/icons/hicolor/512x512/apps/element-desktop.png
%{_datadir}/doc/element-desktop

%changelog
* Sat Dec 26 2026 Malte Kiefer - 1.12.38-1
- Initial packaging
