%global commit 8a73d05042fee39808a1899522281e0f3d51387e

Name:           libzyphra-textnorm-tts
Version:        0.3.2
Release:        1%{?dist}
Summary:        Text normalization for TTS in 43 languages — private library for linux-tts

# The crate itself is MIT (LICENSE in the source); the NeMo-derived
# grammars it ports are Apache-2.0 and the Unicode data is
# Unicode-3.0 (both texts in licenses/ in the source). This is the
# licence line upstream declares in its own Cargo.toml. The vendored
# crates of Source1 keep their own licences (MIT, Apache-2.0 or both,
# crate by crate, as in upstream's debian/copyright).
License:        MIT AND Apache-2.0 AND Unicode-3.0
URL:            https://github.com/Zyphra/zyphra-textnorm

# git archive of Zyphra/zyphra-textnorm at %%commit (the "Release
# 0.3.2" commit of upstream's packaging/zyphra-textnorm).
Source0:        libzyphra-textnorm-tts-0.3.2.tar.xz
# The crates of Cargo.lock, vendored with cargo vendor (checked
# against the crates.io checksums in Cargo.lock), so the build needs
# no network — the same arrangement as upstream's orig tarball.
Source1:        zyphra-textnorm-vendor-0.3.2.tar.xz

BuildRequires:  cargo
BuildRequires:  rust
BuildRequires:  gcc
# For the library-load smoke test in %%check.
BuildRequires:  python3

# A private, dlopen'ed library: keep its soname out of the global
# namespace.
# The build above compiles with -Cdebuginfo=0 (see %%build), so there
# are no debuginfo packages to make.
%global debug_package %{nil}

%global __provides_exclude_from %{_libdir}/linux-tts/.*

%description
zyphra-textnorm turns written text into its spoken form ("$5.32"
becomes "five dollars thirty two cents") for 43 languages. This is
its C ABI as a private shared library, which the linux-tts Speech
Dispatcher modules load with dlopen at run time for the languages
other than Russian (Russian has the modules' own built-in
normalizer).

It installs as %{_libdir}/linux-tts/libzyphra_textnorm.so.0, apart
from everything else in the distribution.

%prep
%autosetup -p1
tar -xf %{SOURCE1}
mkdir -p .cargo-home
printf '[source.crates-io]\nreplace-with = "vendored"\n[source.vendored]\ndirectory = "%s/vendor"\n[net]\noffline = true\n' "$PWD" > .cargo-home/config.toml

%build
export CARGO_HOME=$PWD/.cargo-home
export CARGO_TARGET_DIR=$PWD/target
# Upstream release profile (fat LTO, one codegen unit) OOM-kills rustc on small builders; same C ABI without it.
export CARGO_PROFILE_RELEASE_LTO=off
# Fedora's default RUSTFLAGS end with -Ccodegen-units=1 -Cdebuginfo=2,
# which override the profile above and OOM-kill rustc on this crate
# (giant static language tables) on builders under ~10 GB. Lean flags
# here keep the same C ABI; the -debuginfo package is thin as a
# result, which is the accepted cost for this private library.
export RUSTFLAGS="-Cdebuginfo=0 -Ccodegen-units=16 -Clink-arg=-Wl,-z,relro,-z,now"
# The C ABI (feature capi) as a shared library, as in upstream's
# packaging; upstream's documented static build would put ~60 MB
# into every module that uses it.
cargo rustc --release --frozen --lib --features capi \
    --crate-type cdylib -- \
    -C link-arg=-Wl,-soname,libzyphra_textnorm.so.0 \
    -C link-arg=-Wl,-z,relro,-z,now

%install
install -D -m644 target/release/libzyphra_textnorm.so \
    %{buildroot}%{_libdir}/linux-tts/libzyphra_textnorm.so.0

%check
# The built library loads and answers a version call through its C ABI.
python3 - <<EOF
import ctypes
lib = ctypes.CDLL("target/release/libzyphra_textnorm.so")
lib.zyphra_textnorm_supported(b"en", 2)
print("libzyphra_textnorm loads, C ABI present")
EOF

%files
%license LICENSE licenses/nemo-Apache-2.0.txt licenses/unicode-3.0.txt
%{_libdir}/linux-tts/libzyphra_textnorm.so.0

%changelog
* Thu Dec 24 2026 Boo15mario <boo15mario@users.noreply.github.com> - 0.3.2-1
- Initial Fedora packaging: private zyphra-textnorm C library for
  linux-tts, following upstream's packaging/zyphra-textnorm
  (vendored crates, capi cdylib, private soname path).
