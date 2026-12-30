# sniffnet for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}

Name:           sniffnet
Version:        1.6.0
Release:        2%{?dist}
Summary:        Network traffic monitor
License:        MIT OR Apache-2.0
URL:            https://sniffnet.net

Source0:        https://github.com/GyulyVGC/sniffnet/releases/download/v%{version}/Sniffnet_LinuxRPM_x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/GyulyVGC/sniffnet/v%{version}/LICENSE-MIT#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  rpm
BuildRequires:  tar

BuildRequires:  systemd-rpm-macros
Requires:       hicolor-icon-theme
# The window toolkit loads these at runtime
Requires:       libglvnd-egl
Requires:       libglvnd-glx
Requires:       libwayland-client
Requires:       libwayland-cursor
Requires:       libwayland-egl
Requires:       libX11
Requires:       libX11-xcb
Requires:       libXcursor
Requires:       libXi
Requires:       libxkbcommon
Requires:       libxkbcommon-x11
Requires:       libXrandr
Requires:       vulkan-loader
Requires:       libnotify

%description
Sniffnet shows the network traffic of this machine. Only root and members of the group
sniffnet can run it, add yourself with: sudo usermod -aG sniffnet $USER
Repackaged from the upstream RPM.

%prep
echo '18d17389efc42277cdb4ef0c2a4d48817e20ecb4e1fb061eab8ce2346dbd1d4d  %{SOURCE0}' | sha256sum -c -
echo 'd186600930bec3311df298ce8babd7f190d71eab3f405a13ac1924591c0181ec  %{SOURCE1}' | sha256sum -c -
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

# rpm creates the group from this file
echo 'g sniffnet -' >sniffnet.sysusers
install -Dm0644 sniffnet.sysusers %{buildroot}%{_sysusersdir}/sniffnet.conf
# The menu entry would fail silently for users outside of the group
install -d %{buildroot}%{_libexecdir}
cat >%{buildroot}%{_libexecdir}/sniffnet-launcher <<'WRAPPER'
#!/bin/sh
[ -x %{_bindir}/sniffnet ] && exec %{_bindir}/sniffnet "$@"
notify-send Sniffnet 'Run: sudo usermod -aG sniffnet "$USER", then log in again.'
WRAPPER
chmod 0755 %{buildroot}%{_libexecdir}/sniffnet-launcher
sed -i 's|^Exec=[^ ]*|Exec=%{_libexecdir}/sniffnet-launcher|' %{buildroot}%{_datadir}/applications/sniffnet.desktop
grep -q '^Exec=%{_libexecdir}/sniffnet-launcher' %{buildroot}%{_datadir}/applications/sniffnet.desktop

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE
%{_sysusersdir}/sniffnet.conf
%{_libexecdir}/sniffnet-launcher
%attr(0750,root,sniffnet) %caps(cap_net_raw,cap_net_admin=ep) %{_bindir}/sniffnet
%{_datadir}/applications/sniffnet.desktop
%{_datadir}/icons/hicolor/*/apps/*

%changelog
* Wed Dec 30 2026 Malte Kiefer - 1.6.0-2
- Tell users outside of the sniffnet group why it does not start

* Wed Dec 30 2026 Malte Kiefer - 1.6.0-1
- Initial packaging
