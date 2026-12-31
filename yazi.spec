# Yazi for Fedora (COPR), repack of the upstream release binaries

%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}

Name:           yazi
Version:        26.9.1
Release:        2%{?dist}
Summary:        Terminal file manager
License:        MIT
URL:            https://github.com/sxyazi/yazi

Source0:        https://github.com/sxyazi/yazi/releases/download/v%{version}/yazi-x86_64-unknown-linux-gnu.zip#/yazi-%{version}.zip
Source1:        https://raw.githubusercontent.com/sxyazi/yazi/v%{version}/assets/yazi.desktop#/yazi-%{version}.desktop
Source2:        https://raw.githubusercontent.com/sxyazi/yazi/v%{version}/assets/logo.png#/yazi-%{version}.png

ExclusiveArch:  x86_64

BuildRequires:  unzip
BuildRequires:  desktop-file-utils

Requires:       file
Recommends:     fd-find
Recommends:     ripgrep
Recommends:     fzf
Recommends:     jq
Recommends:     zoxide

%description
Yazi is a fast terminal file manager written in Rust. This package installs
the upstream release binaries yazi and ya with shell completions.

%prep
echo 'a02fe91d3304294048c681f010f1100856872a4e98ecf6927328e888d40a6ad2  %{SOURCE0}' | sha256sum -c -
echo '261a2b6d6f8ff85fe0707e675737cd6fd16d7678ecc19c724b1094707c6e582d  %{SOURCE1}' | sha256sum -c -
echo '7df01d685d6727dcf165f2de5d9145dedca89d38e18f526209a9ec6346ab9915  %{SOURCE2}' | sha256sum -c -
unzip -q %{SOURCE0}

%install
cd yazi-x86_64-unknown-linux-gnu
install -Dm0755 yazi %{buildroot}%{_bindir}/yazi
install -Dm0755 ya %{buildroot}%{_bindir}/ya
install -Dm0644 completions/yazi.bash %{buildroot}%{_datadir}/bash-completion/completions/yazi
install -Dm0644 completions/ya.bash %{buildroot}%{_datadir}/bash-completion/completions/ya
install -Dm0644 completions/yazi.fish %{buildroot}%{_datadir}/fish/vendor_completions.d/yazi.fish
install -Dm0644 completions/ya.fish %{buildroot}%{_datadir}/fish/vendor_completions.d/ya.fish
install -Dm0644 completions/_yazi %{buildroot}%{_datadir}/zsh/site-functions/_yazi
install -Dm0644 completions/_ya %{buildroot}%{_datadir}/zsh/site-functions/_ya
install -Dm0644 completions/yazi.elv %{buildroot}%{_datadir}/elvish/lib/yazi.elv
install -Dm0644 completions/ya.elv %{buildroot}%{_datadir}/elvish/lib/ya.elv
install -Dm0644 %{SOURCE1} %{buildroot}%{_datadir}/applications/yazi.desktop
install -Dm0644 %{SOURCE2} %{buildroot}%{_datadir}/pixmaps/yazi.png
desktop-file-validate %{buildroot}%{_datadir}/applications/yazi.desktop

%files
%dir %{_datadir}/elvish
%dir %{_datadir}/elvish/lib
%license yazi-x86_64-unknown-linux-gnu/LICENSE
%{_bindir}/yazi
%{_bindir}/ya
%{_datadir}/bash-completion/completions/yazi
%{_datadir}/bash-completion/completions/ya
%{_datadir}/fish/vendor_completions.d/yazi.fish
%{_datadir}/fish/vendor_completions.d/ya.fish
%{_datadir}/zsh/site-functions/_yazi
%{_datadir}/zsh/site-functions/_ya
%{_datadir}/elvish/lib/yazi.elv
%{_datadir}/elvish/lib/ya.elv
%{_datadir}/applications/yazi.desktop
%{_datadir}/pixmaps/yazi.png

%changelog
* Wed Dec 30 2026 Malte Kiefer - 26.9.1-2
- Own the elvish directories

* Thu Dec 24 2026 Malte Kiefer - 26.9.1-1
- Initial packaging
