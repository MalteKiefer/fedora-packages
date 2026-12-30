# insomnia for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private
%global         __provides_exclude_from ^/opt/Insomnia.*$
%global         __requires_exclude_from ^/opt/Insomnia.*$

Name:           insomnia
Version:        13.5.0
Release:        2%{?dist}
Summary:        API client for REST, GraphQL and gRPC
License:        Apache-2.0
URL:            https://insomnia.rest

Source0:        https://github.com/Kong/insomnia/releases/download/core@%{version}/Insomnia.Core-%{version}.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/Kong/insomnia/core@%{version}/LICENSE#/%{name}-%{version}.LICENSE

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
# GPU backend of the local model runtime
Requires:       vulkan-loader
Requires:       xdg-utils

%description
Insomnia is a desktop API client.
Repackaged from the upstream RPM.

%prep
echo 'accebe2cddebe927b725837437b6dac779440894bbc4828c2f29a99d93625c2f  %{SOURCE0}' | sha256sum -c -
echo '4197d1eeea274289901dc8b68e16f538ceb535ce1ff592f6895c0a7439908ca2  %{SOURCE1}' | sha256sum -c -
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
# The CUDA backends of the local model runtime need NVIDIA's libraries
rm -rf %{buildroot}/opt/Insomnia/resources/app.asar.unpacked/node_modules/@node-llama-cpp/linux-x64-cuda %{buildroot}/opt/Insomnia/resources/app.asar.unpacked/node_modules/@node-llama-cpp/linux-x64-cuda-ext
mkdir -p %{buildroot}%{_bindir}
ln -s /opt/Insomnia/insomnia %{buildroot}%{_bindir}/insomnia

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%posttrans
[ -e %{_bindir}/insomnia ] || ln -sf /opt/Insomnia/insomnia %{_bindir}/insomnia || :

%files
%license LICENSE
%{_bindir}/insomnia
/opt/Insomnia
%{_datadir}/applications/insomnia.desktop
%{_datadir}/icons/hicolor/*/apps/*

%changelog
* Wed Dec 30 2026 Malte Kiefer - 13.5.0-2
- Keep the command when switching from the vendor package

* Wed Dec 30 2026 Malte Kiefer - 13.5.0-1
- Initial packaging
