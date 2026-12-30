# marktext for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private
%global         __provides_exclude_from ^/opt/MarkText.*$
%global         __requires_exclude_from ^/opt/MarkText.*$

Name:           marktext
Version:        0.24.0
Release:        2%{?dist}
Summary:        Markdown editor with live preview
License:        MIT
URL:            https://github.com/marktext/marktext

Source0:        https://github.com/marktext/marktext/releases/download/v%{version}/marktext-linux-%{version}.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/marktext/marktext/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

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
Requires:       libuuid
Requires:       libX11
Requires:       libxcb
Requires:       libXcomposite
Requires:       libXdamage
Requires:       libXext
Requires:       libXfixes
Requires:       libxkbcommon
Requires:       libxkbfile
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
MarkText is a Markdown editor with a live preview.
Repackaged from the upstream RPM.

%prep
echo '9e026187c5516c8d86b684aef63354b59ef4f8dc6128ed34ba3206fd6df9ba6b  %{SOURCE0}' | sha256sum -c -
echo 'dcba6003d1e8ad62de2e166a2c80ec1ad08cef24f941543ccf8690da7cb89d04  %{SOURCE1}' | sha256sum -c -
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
mkdir -p %{buildroot}%{_bindir}
ln -s /opt/MarkText/marktext %{buildroot}%{_bindir}/marktext

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :
update-mime-database %{_datadir}/mime &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :
update-mime-database %{_datadir}/mime &>/dev/null || :

%posttrans
[ -e %{_bindir}/marktext ] || ln -sf /opt/MarkText/marktext %{_bindir}/marktext || :

%files
%license LICENSE
%{_bindir}/marktext
/opt/MarkText
%{_datadir}/applications/marktext.desktop
%{_datadir}/icons/hicolor/*/apps/*
%{_datadir}/mime/packages/marktext.xml

%changelog
* Wed Dec 30 2026 Malte Kiefer - 0.24.0-2
- Keep the command when switching from the vendor package

* Wed Dec 30 2026 Malte Kiefer - 0.24.0-1
- Initial packaging
