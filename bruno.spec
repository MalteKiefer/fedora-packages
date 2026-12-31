# bruno for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private
%global         __provides_exclude_from ^/opt/Bruno.*$
%global         __requires_exclude_from ^/opt/Bruno.*$

Name:           bruno
Version:        4.4.0
Release:        2%{?dist}
Summary:        API client with plain text collections
License:        MIT
URL:            https://www.usebruno.com

Source0:        https://github.com/usebruno/bruno/releases/download/v%{version}/bruno_%{version}_x86_64_linux.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/usebruno/bruno/v%{version}/license.md#/%{name}-%{version}.LICENSE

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
Bruno is an API client that stores collections as plain text files.
Repackaged from the upstream RPM.

%prep
echo 'c14be089d7eb6f297621b0e6940b887d2adaeba9b5dcb1f0b70173462a5779d4  %{SOURCE0}' | sha256sum -c -
echo '8891070a847e5047bf77d38d88d7dfbab1beab41e37c802b9f5b23f2bbb9c7be  %{SOURCE1}' | sha256sum -c -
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
ln -s /opt/Bruno/bruno %{buildroot}%{_bindir}/bruno

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%posttrans
[ -e %{_bindir}/bruno ] || ln -sf /opt/Bruno/bruno %{_bindir}/bruno || :

%files
%license LICENSE
%{_bindir}/bruno
/opt/Bruno
%{_datadir}/applications/bruno.desktop
%{_datadir}/icons/hicolor/*/apps/*

%changelog
* Wed Dec 30 2026 Malte Kiefer - 4.4.0-2
- Keep the command when switching from the vendor package

* Tue Dec 29 2026 Malte Kiefer - 4.4.0-1
- Initial packaging
