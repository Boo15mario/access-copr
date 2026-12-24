# Fedora port of upstream's packaging/obs/mathcat-for-c.spec.in
# (getlinda/linda), with @VERSION@/@REVISION@ already filled from
# packaging/mathcat/source.json in the LNVDA tree:
#   version 0.7.2, revision d6b7ecce8e83ea11775fb1cc3c92b386de1957cb,
#   sha256 2849c4a21312ac8e84401a33334a2ae077557d19f48e54b764cc32eed2689be9.
# Cargo.lock, install.sh and catch-panics.patch ship next to this spec,
# copied from the LNVDA tree's packaging/mathcat/ at source-prep time;
# vendor.tar.zst is produced by cargo vendor (see ../README.md).
%define revision d6b7ecce8e83ea11775fb1cc3c92b386de1957cb
Name:           mathcat-for-c
Version:        0.7.2
Release:        1%{?dist}
Summary:        MathCAT C interface and rules for mathematical speech, braille and navigation
License:        MIT
URL:            https://github.com/daisy/MathCATForC
Source0:        https://codeload.github.com/daisy/MathCATForC/tar.gz/%{revision}#/MathCATForC-%{version}.tar.gz
Source1:        vendor.tar.zst
Source2:        Cargo.lock
Source3:        install.sh
Patch0:         catch-panics.patch
BuildRequires:  cargo
BuildRequires:  gcc
BuildRequires:  rust
BuildRequires:  zstd

%description
The MathCAT shared library converts MathML to speech and braille. Its rules
and C interface are installed together for use by assistive technologies.

%prep
%setup -q -n MathCATForC-%{revision} -a 1
%patch -P 0 -p1
cp %{SOURCE2} Cargo.lock
mkdir -p .cargo
cat > .cargo/config.toml <<EOF_CONFIG
[source.crates-io]
replace-with = "vendored-sources"
[source.vendored-sources]
directory = "vendor"
EOF_CONFIG

%build
cargo build --frozen --release -j %{_smp_build_ncpus}

%check
cargo test --frozen --release -j %{_smp_build_ncpus} --lib

%install
sh %{SOURCE3} target/release/liblibmathcat_c.so vendor/mathcat-%{version} \
    %{buildroot}%{_libdir} %{buildroot}%{_datadir}

%files
%license %{_defaultlicensedir}/mathcat-for-c
%{_libdir}/libmathcat_c.so.%{version}
%{_datadir}/mathcat

%changelog
* Wed Dec 23 2026 Boo15mario
- Fedora port of the upstream OBS recipe.
