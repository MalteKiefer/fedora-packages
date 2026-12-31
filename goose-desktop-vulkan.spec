# goose-desktop-vulkan for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private
%global         __provides_exclude_from ^/usr/lib/Goose.*$
%global         __requires_exclude_from ^/usr/lib/Goose.*$

Name:           goose-desktop-vulkan
Version:        1.64.0
Release:        2%{?dist}
Summary:        Desktop app of the goose AI agent, Vulkan build
License:        Apache-2.0
URL:            https://github.com/aaif-goose/goose

Source0:        https://github.com/aaif-goose/goose/releases/download/v%{version}/Goose-%{version}-1.x86_64-vulkan.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/aaif-goose/goose/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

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
Requires:       vulkan-loader
Requires:       xdg-utils
# Same files, one of the two
Conflicts:      goose-desktop
Conflicts:      Goose

%description
goose is an AI agent, built with Vulkan for local models on the GPU. The command
is goose-desktop, Fedora's goose package is a different program.
Repackaged from the upstream RPM.

%prep
echo '3b924ba2da250cd070dbb3a0186538f4f14ea35b551af62d5c975b8cf5513161  %{SOURCE0}' | sha256sum -c -
echo '44459b86c2e96fdbfd8a6b5c33d30d4b04b5293fcb2ec96fe4dcc4e0f90b8962  %{SOURCE1}' | sha256sum -c -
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
rm %{buildroot}%{_bindir}/Goose
mkdir -p %{buildroot}%{_bindir}
ln -s /usr/lib/Goose/Goose %{buildroot}%{_bindir}/goose-desktop

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE
%{_bindir}/goose-desktop
%{_prefix}/lib/Goose
%{_datadir}/applications/Goose.desktop
%{_datadir}/pixmaps/Goose.png
%{_docdir}/Goose

%changelog
* Thu Dec 31 2026 Malte Kiefer - 1.64.0-2
- Conflict with the vendor package

* Thu Dec 31 2026 Malte Kiefer - 1.64.0-1
- Initial packaging
