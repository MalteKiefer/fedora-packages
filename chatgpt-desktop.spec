# ChatGPT desktop for Fedora (COPR), repack of the official .deb

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
%global         __provides_exclude_from ^/usr/lib/chatgpt/.*$
%global         __requires_exclude_from ^/usr/lib/chatgpt/.*$

Name:           chatgpt-desktop
Version:        26.1218.151242
Release:        1%{?dist}
Summary:        ChatGPT desktop app
License:        LicenseRef-OpenAI-Proprietary
URL:            https://chatgpt.com/download

Source0:        https://persistent.oaistatic.com/codex-app-prod/linux/deb/pool/main/c/chatgpt/chatgpt_%{version}_amd64.deb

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
Requires:       gdk-pixbuf2
Requires:       glib2
Requires:       gtk3
Requires:       libgcc
Requires:       libglvnd-glx
Requires:       libnotify
Requires:       libsecret
Requires:       libstdc++
Requires:       libusb1
Requires:       libX11
Requires:       libX11-xcb
Requires:       libxcb
Requires:       libXcomposite
Requires:       libXdamage
Requires:       libXext
Requires:       libXfixes
Requires:       libxkbcommon
Requires:       libXrandr
Requires:       mesa-libgbm
Requires:       mesa-vulkan-drivers
Requires:       nspr
Requires:       nss
# Built against OpenSSL 3, openssl3-libs on releases that ship OpenSSL 4
Requires:       libcrypto.so.3()(64bit)
Requires:       pango
Requires:       systemd-libs
Requires:       tpm2-tss
Requires:       xdg-utils
Requires:       xz

Recommends:     git
Conflicts:      chatgpt

%description
Official ChatGPT desktop application by OpenAI, repackaged from the
upstream Debian package. The AppArmor profile of the .deb is not installed,
Fedora uses SELinux.

%prep
echo '351400df263cf2c7ee3590b8ab3f9cf0dbbd81bcdcf665069441114439b5dcd9  %{SOURCE0}' | sha256sum -c -
ar x %{SOURCE0}
tar -xf data.tar.xz

%build
# Prebuilt, nothing to compile.

%install
cp -a usr %{buildroot}/
rm -rf %{buildroot}%{_datadir}/lintian

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license usr/share/doc/chatgpt/copyright
/usr/lib/chatgpt
%{_bindir}/chatgpt
%{_datadir}/applications/chatgpt.desktop
%{_datadir}/pixmaps/chatgpt.png
%{_datadir}/metainfo/com.openai.chatgpt.metainfo.xml
%{_datadir}/swcatalog/xml/*
%{_datadir}/doc/chatgpt

%changelog
* Sat Jan 02 2027 Malte Kiefer - 26.1218.151242-1
- Update to 26.1218.151242

* Thu Dec 31 2026 Malte Kiefer - 26.1218.102019-2
- Conflict with the vendor package

* Mon Dec 28 2026 Malte Kiefer - 26.1218.102019-1
- Update to 26.1218.102019

* Thu Dec 24 2026 Malte Kiefer - 26.1218.51550-1
- Initial packaging
