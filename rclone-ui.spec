# rclone-ui for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}

Name:           rclone-ui
Version:        4.0.0
Release:        3%{?dist}
Summary:        Graphical interface for rclone
License:        Apache-2.0
URL:            https://github.com/rclone-ui/rclone-ui

Source0:        https://github.com/rclone-ui/rclone-ui/releases/download/v%{version}/Rclone-UI-linux-x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/rclone-ui/rclone-ui/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  rpm
BuildRequires:  tar

Requires:       hicolor-icon-theme
Requires:       rclone
Conflicts:      rcui

%description
Rclone UI is a desktop front end for rclone. The command is rcui.
Repackaged from the upstream RPM.

%prep
echo 'edb867949401e01588c5c36cc97d931a4d164a9ab8334c9ce6cbbbadacd9a4e3  %{SOURCE0}' | sha256sum -c -
echo 'c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4  %{SOURCE1}' | sha256sum -c -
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
# The update always fails against Conflicts: rcui and stops running mounts first
bin=%{buildroot}%{_bindir}/rcui
grep -qaF "rclone-ui-update.json" "$bin"
LC_ALL=C sed -i "s|rclone-ui-update\.json|rclone-ui-absent.json|g" "$bin"
if grep -qaF "rclone-ui-update.json" "$bin"; then exit 1; fi

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE
%{_bindir}/rcui
%{_datadir}/applications/org.rclone.ui.desktop
%{_datadir}/icons/hicolor/*/apps/*
%{_datadir}/gnome-shell/extensions/launcher@rclone.org
%{_docdir}/rcui

%changelog
* Thu Dec 31 2026 Malte Kiefer - 4.0.0-3
- Disable the built-in updater, it could never install

* Wed Dec 30 2026 Malte Kiefer - 4.0.0-2
- Conflict with the vendor package

* Wed Dec 30 2026 Malte Kiefer - 4.0.0-1
- Initial packaging
