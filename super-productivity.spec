# super-productivity for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private
%global         __provides_exclude_from ^/opt/Super.*$
%global         __requires_exclude_from ^/opt/Super.*$

Name:           super-productivity
Version:        21.0.0
Release:        2%{?dist}
Summary:        To-do list and time tracker
License:        MIT
URL:            https://super-productivity.com

Source0:        https://github.com/super-productivity/super-productivity/releases/download/v%{version}/superProductivity-x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/super-productivity/super-productivity/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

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
Conflicts:      superProductivity

%description
Super Productivity is a to-do list, time tracker and daily planner.
Repackaged from the upstream RPM.

%prep
echo '4a9199559fd49f0fe9c605774c7d83af8035a0b29e631971cc7efc2f74f29abd  %{SOURCE0}' | sha256sum -c -
echo '2e279de19632b5694d24b0ac06fd5b837ec487bf821302d9ce195379850a5fcb  %{SOURCE1}' | sha256sum -c -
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
ln -s "/opt/Super Productivity/superproductivity" %{buildroot}%{_bindir}/superproductivity

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%posttrans
[ -e %{_bindir}/superproductivity ] || ln -sf "/opt/Super Productivity/superproductivity" %{_bindir}/superproductivity || :

%files
%license LICENSE
%{_bindir}/superproductivity
"/opt/Super Productivity"
%{_datadir}/applications/superproductivity.desktop
%{_datadir}/icons/hicolor/*/apps/*

%changelog
* Thu Dec 31 2026 Malte Kiefer - 21.0.0-2
- Conflict with the vendor package
- Keep the command when switching from the vendor package

* Thu Dec 31 2026 Malte Kiefer - 21.0.0-1
- Update to 21.0.0

* Tue Dec 29 2026 Malte Kiefer - 20.4.0-1
- Initial packaging
