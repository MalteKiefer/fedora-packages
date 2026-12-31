# Zen Browser for Fedora (COPR), repack of the upstream release tarball

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}
%global         __provides_exclude_from ^/opt/zen/.*$
%global         __requires_exclude_from ^/opt/zen/.*$

Name:           zen-browser
Version:        1.28b
Release:        2%{?dist}
Summary:        Firefox based web browser
License:        MPL-2.0
URL:            https://zen-browser.app

Source0:        https://github.com/zen-browser/desktop/releases/download/%{version}/zen.linux-x86_64.tar.xz#/zen-%{version}.tar.xz
Source1:        https://raw.githubusercontent.com/zen-browser/desktop/%{version}/LICENSE#/zen-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  tar
BuildRequires:  xz

Requires:       alsa-lib
Requires:       cairo
Requires:       dbus-libs
Requires:       gdk-pixbuf2
Requires:       glib2
Requires:       gtk3
Requires:       hicolor-icon-theme
Requires:       libX11
Requires:       libxcb
Requires:       libXcomposite
Requires:       libXcursor
Requires:       libXdamage
Requires:       libXext
Requires:       libXfixes
Requires:       libXi
Requires:       libXrandr
Requires:       libXtst
Requires:       pango
Recommends:     libva
Recommends:     pipewire-libs
Requires:       libX11-xcb

%description
Zen Browser is a Firefox based web browser, repackaged from the release
tarball of its developer. Updates come from the package manager.

%prep
echo '40c8bf8ca5027dec36fdaaacf455b773d1957685e8b5c620f2f5c3e15c596da4  %{SOURCE0}' | sha256sum -c -
echo 'c76f740d1521b9bed9ca7a04ad526c310493c62621b1341d623b431736533b30  %{SOURCE1}' | sha256sum -c -
tar -xf %{SOURCE0}
cp %{SOURCE1} LICENSE

%build
# Prebuilt, nothing to compile.

%install
mkdir -p %{buildroot}/opt %{buildroot}%{_bindir} %{buildroot}%{_datadir}/applications
cp -a zen %{buildroot}/opt/zen
ln -s /opt/zen/zen %{buildroot}%{_bindir}/zen-browser
# The built-in updater cannot write here; updates come from dnf
mkdir -p %{buildroot}/opt/zen/distribution
echo '{"policies": {"DisableAppUpdate": true}}' > %{buildroot}/opt/zen/distribution/policies.json
for s in 16 32 48 64 128; do
    install -Dm644 zen/browser/chrome/icons/default/default$s.png \
        %{buildroot}%{_datadir}/icons/hicolor/${s}x${s}/apps/zen-browser.png
done
cat > %{buildroot}%{_datadir}/applications/zen-browser.desktop <<'END'
[Desktop Entry]
Type=Application
Name=Zen Browser
GenericName=Web Browser
Exec=/opt/zen/zen %%u
Icon=zen-browser
Categories=Network;WebBrowser;
MimeType=text/html;application/xhtml+xml;x-scheme-handler/http;x-scheme-handler/https;
StartupNotify=true
StartupWMClass=zen
END

%post
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%postun
update-desktop-database %{_datadir}/applications &>/dev/null || :
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null || :

%files
%license LICENSE
/opt/zen
%{_bindir}/zen-browser
%{_datadir}/applications/zen-browser.desktop
%{_datadir}/icons/hicolor/*/apps/zen-browser.png

%changelog
* Thu Dec 31 2026 Malte Kiefer - 1.28b-2
- Start the real executable so Zen detects itself as default browser
- Require libX11-xcb

* Sat Dec 26 2026 Malte Kiefer - 1.28b-1
- Initial packaging
