# flclash for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private: do not provide them, do not require them
%global         __provides_exclude_from ^/usr/share/FlClash/.*$
%global         __requires_exclude ^(libapp|libconcord_tsnet|libdartjni|libdynamic_color_plugin|libfile_selector_linux_plugin|libflutter_linux_gtk|libjvm|libnative|libsqlite3|liburl_launcher_linux_plugin)\\.so

Name:           flclash
Version:        0.9.7
Release:        3%{?dist}
Summary:        Proxy client based on the Concord core
License:        GPL-3.0-only
URL:            https://github.com/concord-net/FlClash

Source0:        https://github.com/concord-net/FlClash/releases/download/v%{version}/FlClash-%{version}-linux-amd64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/concord-net/FlClash/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  rpm
BuildRequires:  tar

Requires:       hicolor-icon-theme
# Flutter loads OpenGL ES at runtime
Requires:       libGLESv2.so.2()(64bit)
Conflicts:      FlClash

%description
FlClash is a graphical proxy client. The command is FlClash.
Repackaged from the upstream RPM.

%prep
echo '3c011d84d799c746cb03e75124a49f8730f2cb59eb2a854c5151c0e3b775fb2a  %{SOURCE0}' | sha256sum -c -
echo '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986  %{SOURCE1}' | sha256sum -c -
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
# The application installs this service itself
if [ "$1" = 0 ]; then
    systemctl disable --now flclash-helper.service &>/dev/null || :
    rm -f /etc/systemd/system/flclash-helper.service
    systemctl daemon-reload &>/dev/null || :
fi

%files
%license LICENSE
%{_bindir}/FlClash
%{_datadir}/FlClash
%{_datadir}/applications/com.follow.clash.desktop
%{_datadir}/pixmaps/FlClash.png

%changelog
* Thu Dec 31 2026 Malte Kiefer - 0.9.7-3
- Conflict with the vendor package

* Wed Dec 30 2026 Malte Kiefer - 0.9.7-2
- Reload systemd after removing the helper service

* Wed Dec 30 2026 Malte Kiefer - 0.9.7-1
- Initial packaging
