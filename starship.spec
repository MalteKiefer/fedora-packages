# Starship prompt for Fedora (COPR), repack of the static upstream binary

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}

Name:           starship
Version:        1.28.1
Release:        2%{?dist}
Summary:        Cross-shell prompt
License:        ISC
URL:            https://starship.rs

Source0:        https://github.com/starship/starship/releases/download/v%{version}/starship-x86_64-unknown-linux-musl.tar.gz#/starship-%{version}.tar.gz
Source1:        https://raw.githubusercontent.com/starship/starship/v%{version}/LICENSE#/starship-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  tar

%description
Starship is a minimal and fast prompt for any shell. This package installs
the statically linked upstream release binary and shell completions.

%prep
echo 'e37c84a07c3ed34da273934c2474380ddac1f1c67a6593051e8a938b04e3e168  %{SOURCE0}' | sha256sum -c -
echo '2587580d0ec4ddc43d1534745a19ffeec0b63186497c2ed4bc36832da91b13e2  %{SOURCE1}' | sha256sum -c -
tar -xf %{SOURCE0}
cp %{SOURCE1} LICENSE

%install
install -Dm0755 starship %{buildroot}%{_bindir}/starship
install -d %{buildroot}%{_datadir}/bash-completion/completions %{buildroot}%{_datadir}/fish/vendor_completions.d \
           %{buildroot}%{_datadir}/zsh/site-functions %{buildroot}%{_datadir}/elvish/lib
./starship completions bash   > %{buildroot}%{_datadir}/bash-completion/completions/starship
./starship completions fish   > %{buildroot}%{_datadir}/fish/vendor_completions.d/starship.fish
./starship completions zsh    > %{buildroot}%{_datadir}/zsh/site-functions/_starship
./starship completions elvish > %{buildroot}%{_datadir}/elvish/lib/starship.elv

%files
%dir %{_datadir}/elvish
%dir %{_datadir}/elvish/lib
%license LICENSE
%{_bindir}/starship
%{_datadir}/bash-completion/completions/starship
%{_datadir}/fish/vendor_completions.d/starship.fish
%{_datadir}/zsh/site-functions/_starship
%{_datadir}/elvish/lib/starship.elv

%changelog
* Wed Dec 30 2026 Malte Kiefer - 1.28.1-2
- Own the elvish directories

* Thu Dec 24 2026 Malte Kiefer - 1.28.1-1
- Initial packaging
