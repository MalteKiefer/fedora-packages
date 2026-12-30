# Lumo for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}

Name:           lumo
Version:        0.5.12
Release:        2%{?dist}
Summary:        Desktop client for Lumo, Proton's private AI assistant
License:        GPL-3.0-only
URL:            https://lumo.proton.me

Source0:        https://proton.me/download/lumo/linux/%{version}/Lumo-%{version}-1.x86_64.rpm
Source1:        https://raw.githubusercontent.com/ProtonLumo/lumo-desktop/54d374ad3db80d844e22fe67ba352b788728ac31/LICENSE#/lumo.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  cpio
BuildRequires:  rpm

Requires:       hicolor-icon-theme
# Loaded at runtime, so not found by the automatic dependency generator
Requires:       libayatana-appindicator-gtk3

%description
Lumo is the privacy-first AI assistant from Proton, repackaged from the
upstream RPM.

A workaround for WebKit on Wayland+NVIDIA and X11 is applied to the
installed .desktop entry (WEBKIT_DISABLE_DMABUF_RENDERER=1).

%prep
echo '33ed3abab0a1e4a4ae6860b647c3e3b697b4d1daf7dd5fd9207daab335c433ce  %{SOURCE0}' | sha256sum -c -
echo '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986  %{SOURCE1}' | sha256sum -c -
rpm2cpio %{SOURCE0} | cpio -idm --quiet
sed -i 's|^Exec=lumo-desktop|Exec=env WEBKIT_DISABLE_DMABUF_RENDERER=1 LUMO_UPDATE_MANIFEST_URL=disabled lumo-desktop|' usr/share/applications/lumo.desktop
grep -q 'LUMO_UPDATE_MANIFEST_URL=disabled' usr/share/applications/lumo.desktop
cp %{SOURCE1} LICENSE

%build
# Prebuilt, nothing to compile.

%install
cp -a usr %{buildroot}/
# Upstream ships world-writable icons
chmod -R go-w %{buildroot}/usr
# Also covers starts from a terminal, after the next login
install -d %{buildroot}%{_prefix}/lib/environment.d
echo 'LUMO_UPDATE_MANIFEST_URL=disabled' >%{buildroot}%{_prefix}/lib/environment.d/60-lumo.conf

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE
%{_prefix}/lib/environment.d/60-lumo.conf
%{_bindir}/lumo-desktop
%{_datadir}/applications/lumo.desktop
%{_datadir}/icons/hicolor/*/apps/lumo-desktop.png

%changelog
* Wed Dec 30 2026 Malte Kiefer - 0.5.12-2
- Disable the built-in updater, updates come from this repository
- Ship the license

* Sun Dec 27 2026 Malte Kiefer - 0.5.12-1
- Initial packaging
