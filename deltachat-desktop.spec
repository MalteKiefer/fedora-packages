# deltachat-desktop for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private
%global         __provides_exclude_from ^/opt/DeltaChat.*$
%global         __requires_exclude_from ^/opt/DeltaChat.*$

Name:           deltachat-desktop
Version:        2.73.1
Release:        2%{?dist}
Summary:        Messenger that works over e-mail
License:        GPL-3.0-or-later
URL:            https://delta.chat

Source0:        https://github.com/deltachat/deltachat-desktop/releases/download/v%{version}/deltachat-desktop-%{version}.x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/deltachat/deltachat-desktop/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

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
Delta Chat is a decentralized, encrypted messenger.
Repackaged from the upstream RPM.

%prep
echo 'bc45ecd3652031544612d985da4619560c145406c3a13611e66e51747c80b056  %{SOURCE0}' | sha256sum -c -
echo '8ceb4b9ee5adedde47b31e975c1d90c73ad27b6b165a1dcd80c7c545eb65b903  %{SOURCE1}' | sha256sum -c -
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
ln -s /opt/DeltaChat/deltachat-desktop %{buildroot}%{_bindir}/deltachat-desktop

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :
update-mime-database %{_datadir}/mime &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :
update-mime-database %{_datadir}/mime &>/dev/null || :

%posttrans
[ -e %{_bindir}/deltachat-desktop ] || ln -sf /opt/DeltaChat/deltachat-desktop %{_bindir}/deltachat-desktop || :

%files
%license LICENSE
%{_bindir}/deltachat-desktop
/opt/DeltaChat
%{_datadir}/applications/deltachat-desktop.desktop
%{_datadir}/icons/hicolor/*/apps/*
%{_datadir}/mime/packages/deltachat-desktop.xml

%changelog
* Wed Dec 30 2026 Malte Kiefer - 2.73.1-2
- Keep the command when switching from the vendor package

* Wed Dec 30 2026 Malte Kiefer - 2.73.1-1
- Initial packaging
