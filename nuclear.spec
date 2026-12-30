# nuclear for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}

Name:           nuclear
Version:        1.59.1
Release:        1%{?dist}
Summary:        Music player for free sources
License:        AGPL-3.0-only
URL:            https://nuclearplayer.com

Source0:        https://github.com/nukeop/nuclear/releases/download/player@%{version}/Nuclear-%{version}-1.x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/nukeop/nuclear/player@%{version}/LICENSE#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  rpm
BuildRequires:  tar

Requires:       gstreamer1-plugin-libav
Requires:       gstreamer1-plugins-good
Requires:       hicolor-icon-theme

%description
Nuclear streams music from free sources. The command is nuclear-music-player.
Repackaged from the upstream RPM.

%prep
echo 'a2e4b72dc3824bf2a50474535be92ed56b375fbdf60074427e9c10c999fd2a04  %{SOURCE0}' | sha256sum -c -
echo '8486a10c4393cee1c25392769ddd3b2d6c242d6ec7928e1414efff7dfb2f07ef  %{SOURCE1}' | sha256sum -c -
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
%{_bindir}/nuclear-music-player
%{_prefix}/lib/Nuclear
%{_datadir}/applications/Nuclear.desktop
%{_datadir}/icons/hicolor/*/apps/*

%changelog
* Wed Dec 30 2026 Malte Kiefer - 1.59.1-1
- Initial packaging
