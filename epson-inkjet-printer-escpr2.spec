# Epson Inkjet Printer Driver 2 (ESC/P-R) for Fedora (COPR)

Name:           epson-inkjet-printer-escpr2
Version:        1.2.44
Release:        2%{?dist}
Summary:        Epson Inkjet Printer Driver 2 (ESC/P-R) for Linux
License:        GPL-2.0-or-later AND LGPL-2.1-only AND LicenseRef-Epson-EULA
URL:            https://support.epson.net/linux/Printer/LSB_distribution_pages/en/escpr2.php

# Epson's server rejects build machines and no mirror has this driver, so the
# upstream tarball is committed here
Source0:        %{name}-%{version}-1.tar.gz
Patch0:         bug_x86_64.patch

ExclusiveArch:  x86_64 aarch64 %{ix86}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  cups-devel

Requires:       cups
Requires:       ghostscript

%description
Epson Inkjet Printer Driver 2 (ESC/P-R) for Linux. This is the
second-generation ESC/P-R driver that supports newer Epson inkjet and
EcoTank printers not covered by the original escpr driver. It provides
CUPS filter and PPD files with support for features such as duplex
printing, high-resolution output, and additional media types including
Velvet Fine Art Paper.

%prep
echo 'cc938c00bd02618757b643891cd8a28d52f9539c9865874a3cdca379ebb85cd5  %{SOURCE0}' | sha256sum -c -
tar xvf %{SOURCE0}
cd %{name}-%{version}
%patch -P0 -p1
autoreconf -vif

%build
cd %{name}-%{version}

%configure \
    --with-cupsfilterdir=%{_prefix}/lib/cups/filter \
    --with-cupsppddir=%{_datadir}/ppd

%make_build

%install
cd %{name}-%{version}
%make_install

%files
%license %{name}-%{version}/COPYING %{name}-%{version}/COPYING.LIB %{name}-%{version}/COPYING.EPSON
%{_prefix}/lib/cups/filter/epson-escpr2
%{_prefix}/lib/cups/filter/epson-escpr-wrapper2
%{_datadir}/ppd/%{name}/
%{_libdir}/libescpr2.so.*
%exclude %{_libdir}/libescpr2.a
%exclude %{_libdir}/libescpr2.so

%changelog
* Wed Dec 30 2026 Malte Kiefer - 1.2.44-2
- Correct the license tag and ship all license texts

* Thu Dec 24 2026 Malte Kiefer - 1.2.44-1
- Update to 1.2.44, rebase bug_x86_64.patch
- Drop the velvet paper patch, enabled upstream

* Thu Dec 24 2026 Malte Kiefer - 1.2.38-2
- Install the CUPS filters into /usr/lib/cups/filter where cupsd looks for them
