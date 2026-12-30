# freelens for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private
%global         __provides_exclude_from ^/opt/Freelens.*$
%global         __requires_exclude_from ^/opt/Freelens.*$

Name:           freelens
Version:        2.2.0
Release:        2%{?dist}
Summary:        Graphical interface for Kubernetes clusters
License:        MIT
URL:            https://freelens.app

Source0:        https://github.com/freelensapp/freelens/releases/download/v%{version}/Freelens-%{version}-linux-amd64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/freelensapp/freelens/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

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
Freelens is an IDE for Kubernetes clusters.
Repackaged from the upstream RPM.

%prep
echo '9f11e640174b0ca47c42be0be52a1cfbc0cb3039d8ef71120b1efad2d2834c03  %{SOURCE0}' | sha256sum -c -
echo '5c5ec884f824668034ad7ad4a082f151a8a280f896112791fc521560afa9237d  %{SOURCE1}' | sha256sum -c -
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
ln -s /opt/Freelens/freelens %{buildroot}%{_bindir}/freelens

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%posttrans
[ -e %{_bindir}/freelens ] || ln -sf /opt/Freelens/freelens %{_bindir}/freelens || :

%files
%license LICENSE
%{_bindir}/freelens
/opt/Freelens
%{_datadir}/applications/freelens.desktop
%{_datadir}/icons/hicolor/*/apps/*
%{_metainfodir}/app.freelens.Freelens.metainfo.xml

%changelog
* Wed Dec 30 2026 Malte Kiefer - 2.2.0-2
- Keep the command when switching from the vendor package

* Wed Dec 30 2026 Malte Kiefer - 2.2.0-1
- Initial packaging
