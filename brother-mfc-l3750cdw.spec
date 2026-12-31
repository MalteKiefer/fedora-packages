# Brother MFC-L3750CDW LPR/CUPS drivers for Fedora (COPR)
# Repackages upstream i386 .deb from Brother.

%global         debug_package %{nil}
%define         __strip /bin/true
%global         __provides_exclude_from ^/opt/brother/.*$
%global         __requires_exclude_from ^/opt/brother/.*$

Name:           brother-mfc-l3750cdw
Version:        1.0.2
Release:        3%{?dist}
Summary:        LPR and CUPS drivers for the Brother MFC-L3750CDW
License:        GPL-2.0-or-later AND LicenseRef-Brother-EULA
URL:            https://support.brother.com/g/s/id/linux/en/index.html

Source0:        https://download.brother.com/welcome/dlf103934/mfcl3750cdwpdrv-%{version}-0.i386.deb

ExclusiveArch:  x86_64

BuildRequires:  binutils
BuildRequires:  tar
BuildRequires:  coreutils
BuildRequires:  perl-interpreter

Requires:       cups
Requires:       glibc(x86-32)
Requires:       perl-interpreter
# Perl modules the filter scripts load
Requires:       perl(Cwd)
Requires:       perl(File::Copy)
Requires:       file
Requires:       ghostscript
Requires:       which

%description
Linux LPR and CUPS filter/PPD for the Brother MFC-L3750CDW color laser
multifunction printer. This package repackages the upstream i386 .deb
from Brother. The 32-bit print filter requires glibc(x86-32) at runtime.

The package installs the PPD to /usr/share/cups/model/Brother and a
CUPS filter symlink to /usr/lib/cups/filter. It does not auto-add a
printer queue — run `lpadmin` or use the CUPS web UI after install.

%prep
echo '3a0d5f09a265208fdd1b8266ef36286ec294c7a4befa327be81141efabe8590b  %{SOURCE0}' | sha256sum -c -
cp -f %{SOURCE0} %{name}.deb
ar x %{name}.deb
tar -xf data.tar.gz

# Patch cupswrapper: Fedora has no /etc/init.d; neuter the init calls.
perl -i -pe 's#/etc/init\.d#/bin/true #g' \
    ./opt/brother/Printers/mfcl3750cdw/cupswrapper/cupswrappermfcl3750cdw

%build
# Prebuilt — nothing to compile.

%install
# Install /opt tree and /usr/bin/brprintconf_mfcl3750cdw
cp -a opt %{buildroot}/
cp -a usr %{buildroot}/

# Register PPD under the CUPS model tree
install -d %{buildroot}%{_datadir}/cups/model/Brother
install -m 0644 \
    opt/brother/Printers/mfcl3750cdw/cupswrapper/brother_mfcl3750cdw_printer_en.ppd \
    %{buildroot}%{_datadir}/cups/model/Brother/brother_mfcl3750cdw_printer_en.ppd

# CUPS filter symlink — points at the shipped lpd wrapper under /opt
install -d %{buildroot}%{_prefix}/lib/cups/filter
ln -sf /opt/brother/Printers/mfcl3750cdw/cupswrapper/brother_lpdwrapper_mfcl3750cdw \
    %{buildroot}%{_prefix}/lib/cups/filter/brother_lpdwrapper_mfcl3750cdw

# Normalize perms
find %{buildroot}/opt/brother -type d -exec chmod 0755 {} +
chmod 0755 %{buildroot}%{_bindir}/brprintconf_mfcl3750cdw
chmod 0755 %{buildroot}/opt/brother/Printers/mfcl3750cdw/lpd/brmfcl3750cdwfilter
chmod 0755 %{buildroot}/opt/brother/Printers/mfcl3750cdw/lpd/filter_mfcl3750cdw
chmod 0755 %{buildroot}/opt/brother/Printers/mfcl3750cdw/cupswrapper/brother_lpdwrapper_mfcl3750cdw
chmod 0755 %{buildroot}/opt/brother/Printers/mfcl3750cdw/cupswrapper/cupswrappermfcl3750cdw

%post
if [ $1 -eq 1 ] && command -v systemctl >/dev/null 2>&1; then
    systemctl reload-or-try-restart cups.service &>/dev/null || :
fi

%postun
if [ $1 -eq 0 ] && command -v systemctl >/dev/null 2>&1; then
    systemctl reload-or-try-restart cups.service &>/dev/null || :
fi

%files
%dir /opt/brother
%dir /opt/brother/Printers
%dir %{_datadir}/cups/model/Brother
%{_bindir}/brprintconf_mfcl3750cdw
%{_datadir}/cups/model/Brother/brother_mfcl3750cdw_printer_en.ppd
%{_prefix}/lib/cups/filter/brother_lpdwrapper_mfcl3750cdw
/opt/brother/Printers/mfcl3750cdw/

%changelog
* Wed Dec 30 2026 Malte Kiefer - 1.0.2-3
- Own all directories, correct the license tag

* Thu Dec 24 2026 Malte Kiefer - 1.0.2-2
- Install the CUPS filter into /usr/lib/cups/filter where cupsd looks for it
- Require ghostscript, which, file and the Perl modules of the filter

* Tue Apr 21 2026 Malte Kiefer <malte.kiefer@aleph-alpha.com> - 1.0.2-1
- Initial Fedora COPR packaging, repack of upstream Brother i386 .deb
