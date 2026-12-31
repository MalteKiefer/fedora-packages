# opencode-desktop for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}

Name:           opencode-desktop
Version:        2.7.0
Release:        2%{?dist}
Summary:        Desktop app of the opencode AI coding agent
License:        MIT
URL:            https://opencode.ai

Source0:        https://github.com/anomalyco/opencode/releases/download/v%{version}/opencode-desktop-linux-x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/anomalyco/opencode/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  rpm
BuildRequires:  tar

# Loaded at runtime
Requires:       alsa-lib
Requires:       at-spi2-core
Requires:       cups-libs
Requires:       dbus-libs
Requires:       fontconfig
Requires:       hicolor-icon-theme
Requires:       libdrm
Requires:       libwayland-client
Requires:       libX11
Requires:       libxcb
Requires:       libXcomposite
Requires:       libXdamage
Requires:       libXfixes
Requires:       libxkbcommon
Requires:       libxkbcommon-x11
Requires:       libXrandr
Requires:       mesa-libgbm
Requires:       nspr
Requires:       nss
Requires:       pango
Requires:       pulseaudio-libs
Requires:       vulkan-loader
Requires:       xdg-utils
Conflicts:      opencode

%description
OpenCode Desktop, an AI coding agent. The command is opencode.
Repackaged from the upstream RPM.

%prep
echo '532bad91b1a82b98ddb584491f22e08acd9f9264e7f469c6539a880d37634a25  %{SOURCE0}' | sha256sum -c -
echo '625f0f619133f89bbbb2abe37369613dfa1885eba1e50d02170deb62bb42cb6b  %{SOURCE1}' | sha256sum -c -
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
%{_bindir}/opencode
/opt/OpenCode
%{_datadir}/opencode
%{_datadir}/applications/ai.opencode.desktop.desktop
%{_datadir}/applications/opencode-desktop.desktop
%{_datadir}/icons/hicolor/*/apps/*
%{_docdir}/opencode

%changelog
* Thu Dec 31 2026 Malte Kiefer - 2.7.0-2
- Conflict with the vendor package

* Wed Dec 30 2026 Malte Kiefer - 2.7.0-1
- Initial packaging
