# ensu for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
%global         __provides_exclude_from ^/usr/lib/Ensu/.*$
%global         __requires_exclude ^libonnxruntime

Name:           ensu
Version:        0.1.23
Release:        2%{?dist}
Summary:        Local LLM chat app by Ente
License:        AGPL-3.0-only
URL:            https://ente.io

Source0:        https://github.com/ente/ente/releases/download/ensu-v%{version}/Ensu-%{version}-1.x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/ente/ente/ensu-v%{version}/LICENSE#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  rpm
BuildRequires:  tar

Requires:       hicolor-icon-theme
Requires:       vulkan-loader

%description
Ensu runs a language model on the local machine. The command is Ensu.
Repackaged from the upstream RPM.

%prep
echo '53939b001f39d5077c4ed6e8fa8625aa108d19c3886071d3c535f20090a8ad2e  %{SOURCE0}' | sha256sum -c -
echo '0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0  %{SOURCE1}' | sha256sum -c -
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
# Point the updater at a manifest that does not exist. Same length, so the binary stays intact
export LC_ALL=C
grep -qa 'release-info/ensu-desktop.json' %{buildroot}%{_bindir}/Ensu
sed -i 's|release-info/ensu-desktop.json|release-info/none-desktop.json|g' %{buildroot}%{_bindir}/Ensu

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE
%{_bindir}/Ensu
%{_prefix}/lib/Ensu
%{_datadir}/applications/Ensu.desktop
%{_datadir}/icons/hicolor/*/apps/*

%changelog
* Wed Dec 30 2026 Malte Kiefer - 0.1.23-2
- Disable the built-in updater, updates come from this repository
- Follow the upstream move to the ente organisation

* Wed Dec 30 2026 Malte Kiefer - 0.1.23-1
- Initial packaging
