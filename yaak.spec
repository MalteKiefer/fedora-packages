# yaak for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}

Name:           yaak
Version:        2026.9.1
Release:        2%{?dist}
Summary:        API client for REST, GraphQL and gRPC
License:        MIT
URL:            https://yaak.app

Source0:        https://github.com/mountain-loop/yaak/releases/download/v%{version}/yaak-%{version}-1.x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/mountain-loop/yaak/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  rpm
BuildRequires:  tar

Requires:       hicolor-icon-theme

%description
Yaak is a desktop API client. The command is yaak-app-client.
Repackaged from the upstream RPM.

%prep
echo '82cfa30203a6b2be59cde1438ef0e732698e4cfb0dd22dbfed8163ed008de5fe  %{SOURCE0}' | sha256sum -c -
echo 'e69bfc5b751b76dff095ccddec6c5e1e47c4cef784aca41bdb2ff0835480c4f7  %{SOURCE1}' | sha256sum -c -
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
# The built-in updater installs the vendor RPM as root. Replacement keeps the length.
bin=%{buildroot}%{_bindir}/yaak-app-client
grep -qaF "https://update.yaak.app/check/" "$bin"
LC_ALL=C sed -i "s|https://update\.yaak\.app/check/|https://updates.invalid/check/|g" "$bin"
if grep -qaF "https://update.yaak.app/check/" "$bin"; then exit 1; fi

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE
%{_bindir}/yaak-app-client
%{_prefix}/lib/yaak
%{_datadir}/applications/yaak.desktop
%{_datadir}/icons/hicolor/*/apps/*
%{_metainfodir}/app.yaak.Yaak.metainfo.xml

%changelog
* Thu Dec 31 2026 Malte Kiefer - 2026.9.1-2
- Disable the built-in updater, it installed the vendor RPM over this package

* Wed Dec 30 2026 Malte Kiefer - 2026.9.1-1
- Initial packaging
