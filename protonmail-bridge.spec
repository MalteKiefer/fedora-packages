# Proton Mail Bridge for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# The bundled Qt and ICU are private to Bridge
%global         __provides_exclude_from ^/usr/lib/protonmail/.*$
%global         __requires_exclude_from ^/usr/lib/protonmail/.*$

Name:           protonmail-bridge
Version:        3.27.3
Release:        2%{?dist}
Summary:        Local IMAP and SMTP bridge for Proton Mail
License:        GPL-3.0-or-later
URL:            https://proton.me/mail/bridge

Source0:        https://github.com/ProtonMail/proton-bridge/releases/download/v%{version}/protonmail-bridge-%{version}-1.x86_64.rpm
Source1:        https://github.com/ProtonMail/proton-bridge/releases/download/v%{version}/bridge_pubkey.gpg

ExclusiveArch:  x86_64

BuildRequires:  cpio
BuildRequires:  rpm

Requires:       cups-libs
Requires:       dbus-libs
Requires:       dejavu-sans-fonts
Requires:       fontconfig
Requires:       glib2
Requires:       gtk3
Requires:       hicolor-icon-theme
Requires:       libEGL
Requires:       libfido2
Requires:       libglvnd-glx
Requires:       libglvnd-opengl
Requires:       libsecret
Requires:       libwayland-cursor
Requires:       libwayland-egl
Requires:       libxkbcommon-x11
Requires:       xcb-util-cursor
Requires:       xcb-util-keysyms
Requires:       xcb-util-wm

%description
Proton Mail Bridge encrypts and decrypts mail between a desktop mail client
and Proton Mail, repackaged from the upstream RPM. A paid Proton plan and a
keyring (GNOME Keyring, KWallet or pass) are needed.

%prep
echo '145fb0ebdf1a90698b0f2e96b5b727f781b51a6f4495480eb0423b21b1ee6b92  %{SOURCE0}' | sha256sum -c -
echo 'd5279ed2dc52ffad8875569df0bcca45bd7448bf737fe79722762337e204c221  %{SOURCE1}' | sha256sum -c -
mkdir keys
rpmkeys --dbpath "$PWD/keys" --import %{SOURCE1}
LC_ALL=C rpmkeys --dbpath "$PWD/keys" --checksig %{SOURCE0} | grep -q 'digests signatures OK'
rpm2cpio %{SOURCE0} | cpio -idm --quiet
cp usr/share/doc/protonmail/bridge/LICENSE LICENSE

%build
# Prebuilt, nothing to compile.

%install
cp -a usr %{buildroot}/
# Development files of the upstream build
rm -rf %{buildroot}/usr/lib/protonmail/bridge/lib/{cmake,pkgconfig,*.a}

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE
%{_bindir}/protonmail-bridge
/usr/lib/protonmail
%{_datadir}/applications/protonmail-bridge.desktop
%{_datadir}/applications/ch.proton.bridge-gui.desktop
%{_datadir}/icons/hicolor/scalable/apps/protonmail-bridge.svg
%{_datadir}/doc/protonmail

%changelog
* Wed Dec 30 2026 Malte Kiefer - 3.27.3-2
- Verify the upstream package signature

* Sun Dec 27 2026 Malte Kiefer - 3.27.3-1
- Initial packaging
