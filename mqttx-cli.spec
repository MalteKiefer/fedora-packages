# mqttx-cli for Fedora (COPR), repack of the official binary

# Prebuilt upstream binaries: no debuginfo, no stripping or shebang rewriting
%global         debug_package %{nil}
%global         _build_id_links none
%global         __os_install_post %{nil}

Name:           mqttx-cli
Version:        1.14.1
Release:        1%{?dist}
Summary:        Command line MQTT client
License:        Apache-2.0
URL:            https://mqttx.app

Source0:        https://github.com/emqx/MQTTX/releases/download/v%{version}/mqttx-cli-linux-x64#/%{name}-%{version}
Source1:        https://raw.githubusercontent.com/emqx/MQTTX/v%{version}/LICENSE#/%{name}-%{version}.LICENSE

ExclusiveArch:  x86_64

BuildRequires:  tar

%description
MQTTX CLI publishes and subscribes to MQTT topics. The command is mqttx-cli.
Installs the upstream release binary.

%prep
echo '37700f62bef8393e830f64904975bbd5b51875cd9f922ad02c6012dee01586cd  %{SOURCE0}' | sha256sum -c -
echo 'c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4  %{SOURCE1}' | sha256sum -c -
cp %{SOURCE0} mqttx-cli
cp %{SOURCE1} LICENSE

%build
# Prebuilt, nothing to compile.

%install
install -Dm0755 mqttx-cli %{buildroot}%{_bindir}/mqttx-cli

%files
%license LICENSE
%{_bindir}/mqttx-cli

%changelog
* Wed Dec 30 2026 Malte Kiefer - 1.14.1-1
- Initial packaging
