# RustDesk for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Libraries private to RustDesk
%global         __provides_exclude_from ^/usr/(share|lib)/rustdesk/.*$
%global         __requires_exclude ^lib(app|rustdesk|drmtap|flutter_[a-z_]+|[a-z_]+_plugin)\\.so.*$

Name:           rustdesk
Version:        1.5.5
Release:        3%{?dist}
Summary:        Remote desktop client and server
License:        AGPL-3.0-only
URL:            https://rustdesk.com

Source0:        https://github.com/rustdesk/rustdesk/releases/download/%{version}/rustdesk-%{version}-0.x86_64.rpm
Source1:        https://raw.githubusercontent.com/rustdesk/rustdesk/%{version}/LICENCE#/rustdesk-%{version}.LICENCE

ExclusiveArch:  x86_64

BuildRequires:  cpio
BuildRequires:  rpm
BuildRequires:  systemd-rpm-macros
BuildRequires:  desktop-file-utils

Requires:       alsa-lib
Requires:       gstreamer1-plugins-base
Requires:       gtk3
Requires:       hicolor-icon-theme
Requires:       libva
Requires:       libXfixes
Requires:       libxcb
Requires:       procps-ng
# Screen sharing on Wayland
Recommends:     pipewire-gstreamer
Recommends:     libxdo
Recommends:     libayatana-appindicator-gtk3

%description
RustDesk is a remote desktop application, repackaged from the upstream RPM.
Unattended access needs the service: systemctl enable --now rustdesk

%prep
echo '0173b9749837c4a8cd6cf76de70788702d190189fbbb14b88cdcaf9ab3a5ca0e  %{SOURCE0}' | sha256sum -c -
echo '8486a10c4393cee1c25392769ddd3b2d6c242d6ec7928e1414efff7dfb2f07ef  %{SOURCE1}' | sha256sum -c -
rpm2cpio %{SOURCE0} | cpio -idm --quiet
cp %{SOURCE1} LICENSE

%build
# Prebuilt, nothing to compile.

%install
rm -rf usr/lib/.build-id
cp -a usr %{buildroot}/
# Upstream's pattern also kills "dnf upgrade rustdesk"
sed -i 's|pkill -f "rustdesk --"|pkill -f "^([^ ]*/)?rustdesk --"|' usr/share/rustdesk/files/rustdesk.service
grep -qF '"^([^ ]*/)?rustdesk --"' usr/share/rustdesk/files/rustdesk.service
install -Dm644 usr/share/rustdesk/files/rustdesk.service %{buildroot}%{_unitdir}/rustdesk.service
install -Dm644 usr/share/rustdesk/files/rustdesk.desktop %{buildroot}%{_datadir}/applications/rustdesk.desktop
install -Dm644 usr/share/rustdesk/files/rustdesk-link.desktop %{buildroot}%{_datadir}/applications/rustdesk-link.desktop
mkdir -p %{buildroot}%{_bindir}
ln -s /usr/share/rustdesk/rustdesk %{buildroot}%{_bindir}/rustdesk

%post
%systemd_post rustdesk.service
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%preun
%systemd_preun rustdesk.service

%postun
%systemd_postun_with_restart rustdesk.service
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%posttrans
unit=%{_sysconfdir}/systemd/system/rustdesk.service
# Only the vendor's copy, recognised by its unpatched stop command
if grep -qsF 'pkill -f "rustdesk --"' "$unit"; then
    enabled=$(systemctl is-enabled rustdesk.service 2>/dev/null || :)
    rm -f "$unit"
    systemctl daemon-reload &>/dev/null || :
    if [ "$enabled" = enabled ]; then
        systemctl reenable rustdesk.service &>/dev/null || :
    fi
    systemctl try-restart rustdesk.service &>/dev/null || :
fi

%files
%license LICENSE
%{_bindir}/rustdesk
/usr/lib/rustdesk
/usr/share/rustdesk
%{_unitdir}/rustdesk.service
%{_datadir}/applications/rustdesk.desktop
%{_datadir}/applications/rustdesk-link.desktop
%{_datadir}/icons/hicolor/*/apps/rustdesk.*

%changelog
* Thu Dec 31 2026 Malte Kiefer - 1.5.5-3
- Remove the unit copy left by the vendor package

* Wed Dec 30 2026 Malte Kiefer - 1.5.5-2
- Recommend the libraries loaded at runtime
- Stop killing unrelated processes when the service stops

* Sat Dec 26 2026 Malte Kiefer - 1.5.5-1
- Initial packaging
