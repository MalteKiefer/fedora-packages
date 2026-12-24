# Epson Inkjet Printer Driver (ESC/P-R) for Fedora (COPR)

Name:           epson-inkjet-printer-escpr
Version:        1.8.10
Release:        1%{?dist}
Summary:        Epson Inkjet Printer Driver (ESC/P-R) for Linux
License:        GPL-2.0-or-later
URL:            http://support.epson.net/linux/Printer/LSB_distribution_pages/en/escpr.php

# Epson's server rejects build machines, Debian mirrors the upstream tarball
Source0:        https://deb.debian.org/debian/pool/main/e/%{name}/%{name}_%{version}.orig.tar.gz

ExclusiveArch:  x86_64 aarch64

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  cups-devel

Requires:       cups
Requires:       ghostscript

%description
Epson Inkjet Printer Driver (ESC/P-R) for Linux. This package provides
CUPS filter and PPD files for a wide range of Epson inkjet printers,
enabling full printing support including color management, borderless
printing, and multiple paper sizes. The driver communicates with the
printer using the ESC/P-R raster command protocol.

%prep
echo '05bba6cfff028b46272d8d430dd421491c0c71b9f813ba33d611e3a3dcaa138e  %{SOURCE0}' | sha256sum -c -
%setup -q
autoreconf -vif

%build
CFLAGS="%{optflags} -Wno-implicit-function-declaration"

%configure \
    --with-cupsfilterdir=%{_prefix}/lib/cups/filter \
    --with-cupsppddir=%{_datadir}/ppd

%make_build

%install
%make_install

%files
%license COPYING
%{_prefix}/lib/cups/filter/epson-escpr
%{_prefix}/lib/cups/filter/epson-escpr-wrapper
%{_datadir}/ppd/%{name}/
%{_libdir}/libescpr.so.*
%exclude %{_libdir}/libescpr.a
%exclude %{_libdir}/libescpr.so

%changelog
* Thu Dec 24 2026 Malte Kiefer - 1.8.10-1
- Update to 1.8.10, take the source from Debian

* Thu Dec 24 2026 Malte Kiefer - 1.8.8-2
- Install the CUPS filters into /usr/lib/cups/filter where cupsd looks for them
