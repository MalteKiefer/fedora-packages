# zettlr for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private
%global         __provides_exclude_from ^/usr/lib/zettlr.*$
%global         __requires_exclude_from ^/usr/lib/zettlr.*$

Name:           zettlr
Version:        4.11.1
Release:        1%{?dist}
Summary:        Markdown editor for academic writing
License:        GPL-3.0-only
URL:            https://zettlr.com

Source0:        https://github.com/Zettlr/Zettlr/releases/download/v%{version}/Zettlr-%{version}-x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/Zettlr/Zettlr/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  rpm
BuildRequires:  tar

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
Zettlr is a Markdown editor for notes and publications.
Repackaged from the upstream RPM.

%prep
echo '29225d657163d60c33f6bcb81873f76b61850bd1847cdb7e11d62ce6489c802d  %{SOURCE0}' | sha256sum -c -
echo 'ad64ffba025cc70eb2f5fa51fa17ced27e0755f1015dc2a26d64d2140cea13f1  %{SOURCE1}' | sha256sum -c -
rm -rf root payload.tar
mkdir root
# rpm2archive also reads payloads that rpm2cpio cannot convert
rpm2archive - <%{SOURCE0} >payload.tar
tar -xf payload.tar -C root
cp %{SOURCE1} LICENSE

%build
# Prebuilt, nothing to compile.

%install
mkdir -p %{buildroot}
cp -a root/. %{buildroot}/
rm -rf %{buildroot}/usr/lib/.build-id
# Nothing may be writable for other users
chmod -R u+w,go-w %{buildroot}

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE
%{_bindir}/zettlr
%{_prefix}/lib/zettlr
%{_datadir}/applications/zettlr.desktop
%{_datadir}/pixmaps/zettlr.png
%{_docdir}/zettlr

%changelog
* Wed Dec 30 2026 Malte Kiefer - 4.11.1-1
- Initial packaging
