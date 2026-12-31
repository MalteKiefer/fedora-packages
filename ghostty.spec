# Ghostty for Fedora (COPR), built from the official source tarball

# Zig binaries: no debuginfo
%global         debug_package %{nil}
%global         zig_version 0.17.0

Name:           ghostty
Version:        1.4.0
Release:        2%{?dist}
Summary:        Fast terminal emulator with native UI
License:        MIT
URL:            https://ghostty.org

Source0:        https://release.files.ghostty.org/%{version}/ghostty-%{version}.tar.gz
# Fedora does not ship the Zig release Ghostty requires
Source1:        https://ziglang.org/download/%{zig_version}/zig-x86_64-linux-%{zig_version}.tar.xz
# Dependency of translate_c that Zig would clone from codeberg.org, which often fails.
# Unpacked into zig-pkg/ under the hash that translate_c pins.
%global         arocc_hash aro-0.0.0-JSD1QtuBNwCASyBtNF3pqTl_W3oAJQGEVyFAtrBSE_Pa
Source2:        https://codeberg.org/ziglang/arocc/archive/d0c8c4d9c55daa7ef6e40cf0f630a5b5e900989b.tar.gz#/arocc-d0c8c4d.tar.gz

ExclusiveArch:  x86_64

BuildRequires:  blueprint-compiler
BuildRequires:  gettext
BuildRequires:  gtk4-devel
BuildRequires:  gtk4-layer-shell-devel
BuildRequires:  libadwaita-devel
BuildRequires:  pandoc
BuildRequires:  pkgconf-pkg-config
BuildRequires:  pkgconfig(egl)
BuildRequires:  xz

%description
Ghostty is a terminal emulator that uses native UI and GPU acceleration.

%prep
echo 'cb188ac6c3a8278d5fd7bfef15d8c017104c87f638b5560eb38024a71ae0f005  %{SOURCE0}' | sha256sum -c -
echo '1cbe9df9f27e6b78d14ccbca43b6703a404ef79ef1c463de901d7f088d4e2026  %{SOURCE1}' | sha256sum -c -
%setup -q -a 1
# zig computes the hash of the content, it has to be the one the build asks for
[ "$(ZIG_GLOBAL_CACHE_DIR="$PWD/zc" ./zig-x86_64-linux-%{zig_version}/zig fetch %{SOURCE2})" = "%{arocc_hash}" ]
mkdir -p zig-pkg/%{arocc_hash}
tar -xzf %{SOURCE2} --strip-components=1 -C zig-pkg/%{arocc_hash}

%build
# Zig fetches the dependencies pinned by hash in build.zig.zon (network build)
export ZIG_GLOBAL_CACHE_DIR="$PWD/.zig-cache-global"
# Dependency downloads fail now and then; finished steps stay cached between tries
for try in 1 2 3 4 5; do
    DESTDIR="$PWD/stage" ./zig-x86_64-linux-%{zig_version}/zig build \
        -j%{_smp_build_ncpus} --prefix /usr -Doptimize=ReleaseFast -Dcpu=baseline -Dpie=true -Demit-docs=true && break
    [ $try = 5 ] && exit 1
    sleep 30
done

%install
cp -a stage/usr %{buildroot}/
# ncurses-term owns this entry, xterm-ghostty stays
rm %{buildroot}%{_datadir}/terminfo/g/ghostty
# Static libraries are not shipped. Their member names carry paths, which
# breaks strip in brp-strip-lto.
find %{buildroot}%{_prefix} -name '*.a' -delete

%files
%license LICENSE
%{_bindir}/ghostty
%{_datadir}/*
%{_prefix}/lib*/*
%{_includedir}/*

%changelog
* Wed Dec 30 2026 Malte Kiefer - 1.4.0-2
- Drop the terminfo file ncurses-term owns
- Verify the arocc source
- Build the man pages and documentation

* Sun Dec 27 2026 Malte Kiefer - 1.4.0-1
- Initial packaging
