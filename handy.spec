# Handy speech-to-text for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled ggml and transcribe libraries are private to Handy
%global         __provides_exclude_from ^/usr/lib/Handy/.*$
%global         __requires_exclude ^lib(ggml|transcribe).*$

Name:           handy
Version:        0.10.3
Release:        2%{?dist}
Summary:        Offline speech-to-text application
License:        MIT
URL:            https://handy.computer

Source0:        https://github.com/cjpais/Handy/releases/download/v%{version}/Handy-%{version}-1.x86_64.rpm
Source1:        https://raw.githubusercontent.com/cjpais/Handy/v%{version}/LICENSE#/handy-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  cpio
BuildRequires:  rpm

# Loaded at runtime, so not found by the automatic dependency generator
Requires:       libappindicator-gtk3
# Typing the transcript into the focused window (Wayland and X11)
Recommends:     wtype
Recommends:     xdotool

%description
Handy is a free and open source speech-to-text application that works
completely offline, repackaged from the upstream RPM.

%prep
echo '3f018419d2efa734f0a9e355c406fa3cd8f8e49a640fd8570611f5f598ce83ee  %{SOURCE0}' | sha256sum -c -
echo '3564e8ec14055ed54f896e8660a62627ea4fc3a1b64f72b798593df00e1f4edc  %{SOURCE1}' | sha256sum -c -
rpm2cpio %{SOURCE0} | cpio -idm --quiet
cp %{SOURCE1} LICENSE
sed -i 's|^Exec=handy|Exec=env HANDY_DISABLE_UPDATER=1 handy|' usr/share/applications/Handy.desktop
grep -q '^Exec=env HANDY_DISABLE_UPDATER=1 handy' usr/share/applications/Handy.desktop

%build
# Prebuilt, nothing to compile.

%install
cp -a usr %{buildroot}/
# Also covers starts from a terminal, after the next login
install -d %{buildroot}%{_prefix}/lib/environment.d
echo 'HANDY_DISABLE_UPDATER=1' >%{buildroot}%{_prefix}/lib/environment.d/60-handy.conf

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE
%{_bindir}/handy
/usr/lib/Handy
%{_prefix}/lib/environment.d/60-handy.conf
%{_datadir}/applications/Handy.desktop
%{_datadir}/icons/hicolor/*/apps/handy.png

%changelog
* Wed Dec 30 2026 Malte Kiefer - 0.10.3-2
- Disable the built-in updater, updates come from this repository

* Fri Dec 25 2026 Malte Kiefer - 0.10.3-1
- Initial packaging
