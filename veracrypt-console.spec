# VeraCrypt console build for Fedora (COPR), repack of the official .rpm files

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}

%global         fedora_low  43
%global         fedora_high 44

Name:           veracrypt-console
Version:        1.26.31
Release:        2%{?dist}
Summary:        Disk encryption with strong security, command line only
License:        Apache-2.0 AND LicenseRef-TrueCrypt-3.0
URL:            https://veracrypt.jp

# One source package serves every chroot, so it carries both upstream builds
Source0:        https://github.com/veracrypt/VeraCrypt/releases/download/VeraCrypt_%{version}/veracrypt-console-%{version}-Fedora-%{fedora_low}-x86_64.rpm
Source1:        https://github.com/veracrypt/VeraCrypt/releases/download/VeraCrypt_%{version}/veracrypt-console-%{version}-Fedora-%{fedora_high}-x86_64.rpm

ExclusiveArch:  x86_64

BuildRequires:  cpio
BuildRequires:  rpm

Requires:       device-mapper
# fusermount for the FUSE 2 interface VeraCrypt uses
Requires:       fuse
# Mounting needs root, VeraCrypt asks through sudo
Requires:       sudo
# Same file names as the package with the graphical interface
Conflicts:      veracrypt

%description
VeraCrypt creates and mounts encrypted volumes, compatible across Linux,
Windows and macOS. This build has no graphical interface. Repackaged from the upstream RPM. Upstream builds for
Fedora 43 and 44 only, newer releases use the Fedora 44 build.

%prep
echo '7df0412a3f8fe8b9b915765a7631a9b0cf1fe06de2c35abb11f37c270e7ceeb1  %{SOURCE0}' | sha256sum -c -
echo '913beaaf17863dde0d3710a67d7919b773dc461045d8247678ecaf23d3aea877  %{SOURCE1}' | sha256sum -c -
%if 0%{?fedora} <= %{fedora_low}
rpm2cpio %{SOURCE0} | cpio -idm --quiet
%else
rpm2cpio %{SOURCE1} | cpio -idm --quiet
%endif
cp usr/share/doc/veracrypt/License.txt LICENSE

%build
# Prebuilt, nothing to compile.

%install
# dnf removes the package, the upstream uninstall script must not
rm usr/bin/veracrypt-uninstall.sh
# /usr/sbin is a link to /usr/bin on Fedora
mv usr/sbin/mount.veracrypt usr/bin/
rmdir usr/sbin
cp -a usr %{buildroot}/

%preun
if [ $1 -eq 0 ] && grep -q veracrypt_aux_mnt /proc/mounts; then
    echo 'Error: dismount all VeraCrypt volumes first (veracrypt -d).' >&2
    exit 1
fi

%files
%license LICENSE
%{_bindir}/veracrypt
%{_bindir}/mount.veracrypt
%{_datadir}/veracrypt
%{_datadir}/doc/veracrypt

%changelog
* Wed Dec 30 2026 Malte Kiefer - 1.26.31-2
- Refuse removal while volumes are mounted

* Tue Dec 29 2026 Malte Kiefer - 1.26.31-1
- Initial packaging
