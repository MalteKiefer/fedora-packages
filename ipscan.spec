# ipscan for Fedora (COPR), repack of the official .rpm

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}

Name:           ipscan
Version:        3.12.3
Release:        1%{?dist}
Summary:        Angry IP Scanner, a network scanner
License:        GPL-2.0-or-later
URL:            https://angryip.org

Source0:        https://github.com/angryip/ipscan/releases/download/%{version}/ipscan-%{version}-1.x86_64.rpm#/%{name}-%{version}.rpm
Source1:        https://raw.githubusercontent.com/angryip/ipscan/%{version}/LICENSE#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  rpm
BuildRequires:  tar

Requires:       gtk3
Requires:       (java-25-openjdk or java-latest-openjdk)
Requires:       libnotify

%description
Angry IP Scanner scans addresses and ports of a network.
Repackaged from the upstream RPM.

%prep
echo '1abdd0a6071fbcf7b8f28f2e6955a62f3b4d790c8802f3541db56fc68a529c57  %{SOURCE0}' | sha256sum -c -
echo '97482b9b80d03b329b0cbae11e9042d1c9ba1d879e2aa5204fb575f63989fa6a  %{SOURCE1}' | sha256sum -c -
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
%{_bindir}/ipscan
%{_prefix}/lib64/ipscan
%{_datadir}/applications/net.azib.ipscan.desktop
%{_datadir}/pixmaps/net.azib.ipscan.png

%changelog
* Fri Jan 01 2027 Malte Kiefer - 3.12.3-1
- Update to 3.12.3

* Wed Dec 30 2026 Malte Kiefer - 3.12.2-1
- Initial packaging
