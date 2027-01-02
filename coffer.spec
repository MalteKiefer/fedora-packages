# Coffer for Fedora (COPR), built from the release tag

Name:           coffer
Version:        1.0.0
Release:        1%{?dist}
Summary:        Encrypted backups with restic
License:        MIT
URL:            https://github.com/MalteKiefer/coffer

Source0:        https://github.com/MalteKiefer/coffer/archive/refs/tags/v%{version}/coffer-%{version}.tar.gz

BuildArch:      noarch

BuildRequires:  appstream
BuildRequires:  desktop-file-utils
BuildRequires:  gettext
BuildRequires:  gtk4
BuildRequires:  libadwaita
BuildRequires:  libsecret
BuildRequires:  make
BuildRequires:  python3
BuildRequires:  python3-gobject
BuildRequires:  restic

Requires:       gobject-introspection
Requires:       gtk4
Requires:       libadwaita >= 1.5
Requires:       libsecret
Requires:       python3 >= 3.11
Requires:       python3-gobject
Requires:       restic >= 0.17
Requires:       systemd
Recommends:     openssh-clients

%description
Coffer backs up folders with restic to cloud storage, a server or a drive,
on a schedule, and restores them.

%prep
echo 'dffdfd554e03a3b98247003aa5748acaab6f0550efa74eb89c6ba52ece899603  %{SOURCE0}' | sha256sum -c -
%autosetup

%build
%make_build mo

%install
make install DESTDIR=%{buildroot} PREFIX=%{_prefix}

%check
make test
desktop-file-validate %{buildroot}%{_datadir}/applications/me.pinlo.coffer.desktop
appstreamcli validate --no-net %{buildroot}%{_metainfodir}/me.pinlo.coffer.metainfo.xml

%files
%license LICENSE
%doc README.md CHANGELOG.md SECURITY.md
%{_bindir}/coffer
%{_datadir}/coffer
%{_datadir}/applications/me.pinlo.coffer.desktop
%{_metainfodir}/me.pinlo.coffer.metainfo.xml
%{_datadir}/icons/hicolor/scalable/apps/me.pinlo.coffer.svg
%{_datadir}/icons/hicolor/symbolic/apps/me.pinlo.coffer-symbolic.svg
%{_datadir}/locale/*/LC_MESSAGES/coffer.mo

%changelog
* Sat Jan 02 2027 Malte Kiefer - 1.0.0-1
- Initial packaging
