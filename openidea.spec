# openidea for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
# Bundled libraries are private: do not provide them, do not require them
%global         __provides_exclude_from ^/usr/lib/OpenIDEA/.*$
%global         __requires_exclude ^(libgsttauriasset|libjvm)\.so

Name:           openidea
Version:        0.1.64
Release:        3%{?dist}
Summary:        IDE for running several coding agents in parallel
License:        Apache-2.0
URL:            https://github.com/l0ng-ai/openidea

Source0:        https://github.com/l0ng-ai/openidea/releases/download/v%{version}/OpenIDEA-%{version}-1.x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/l0ng-ai/openidea/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  rpm
BuildRequires:  tar

Requires:       hicolor-icon-theme
Requires:       libayatana-appindicator3.so.1()(64bit)
Requires:       libgtk-3.so.0()(64bit)
Requires:       libwebkit2gtk-4.1.so.0()(64bit)
Conflicts:      open-idea

%description
OpenIDEA is an IDE with a workspace for coding agents, repackaged from the
upstream RPM.

%prep
echo '135cf95bfc0d13a0b6b0449dc7f7650af08dab7e31de3dfbd3e38f6c89418c80  %{SOURCE0}' | sha256sum -c -
echo 'cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30  %{SOURCE1}' | sha256sum -c -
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
# The update always fails against Conflicts: open-idea. The variable replaces every endpoint,
# a value that is no URL makes the automatic check only log a warning.
sed -i 's|^Exec=openidea|Exec=env OPENIDEA_UPDATE_ENDPOINT=disabled openidea|' %{buildroot}%{_datadir}/applications/OpenIDEA.desktop
grep -q '^Exec=env OPENIDEA_UPDATE_ENDPOINT=disabled openidea' %{buildroot}%{_datadir}/applications/OpenIDEA.desktop
install -d %{buildroot}%{_prefix}/lib/environment.d
echo 'OPENIDEA_UPDATE_ENDPOINT=disabled' >%{buildroot}%{_prefix}/lib/environment.d/60-openidea.conf

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE
%{_bindir}/openidea
%{_prefix}/lib/environment.d/60-openidea.conf
/usr/lib/OpenIDEA
%{_datadir}/applications/OpenIDEA.desktop
%{_datadir}/icons/hicolor/*/apps/*

%changelog
* Thu Dec 31 2026 Malte Kiefer - 0.1.64-3
- Disable the built-in updater, it could never install

* Wed Dec 30 2026 Malte Kiefer - 0.1.64-2
- Conflict with the vendor package

* Tue Dec 29 2026 Malte Kiefer - 0.1.64-1
- Update to 0.1.64

* Tue Dec 29 2026 Malte Kiefer - 0.1.63-1
- Initial packaging
