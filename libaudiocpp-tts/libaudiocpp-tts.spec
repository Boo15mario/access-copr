%global commit 7c0253d24a754f77484c2930a1b84e2e1435d3e8
%global shortcommit 7c0253d
%global commitdate 20261217
%global privdir %{_libdir}/linux-tts

Name:           libaudiocpp-tts
Version:        0.9.8
Release:        1.git%{commitdate}.%{shortcommit}%{?dist}
Summary:        audio.cpp speech models on ggml — private copy for linux-tts

# audio.cpp itself: Apache-2.0. Bundled ggml: MIT (its sycl/openvino
# parts Apache-2.0); sentencepiece: Apache-2.0, with protobuf-lite and
# darts_clone at BSD-3-Clause and esaxx at MIT; llama_tokenizer, cJSON,
# libyaml, utf8proc: MIT; lz4: BSD-2-Clause. The full per-file mapping
# is debian/copyright in upstream's packaging/audiocpp-tts.
License:        Apache-2.0 AND MIT AND BSD-2-Clause AND BSD-3-Clause
URL:            https://github.com/0xShug0/audio.cpp

# git archive of audio.cpp at %%commit, with the Files-Excluded paths
# of upstream's debian/copyright removed (model weights, test and demo
# audio of unclear licences, the web UI, documentation, and the model
# families the library build does not use) — the same source as
# upstream's audiocpp-tts 0.9.8+git20261217.7c0253d+ds.
Source0:        libaudiocpp-tts-0.9.8.tar.xz
# The pkg-config template of upstream's packaging (audio.cpp itself
# ships none); @LIBDIR@/@VERSION@ are substituted in %%install.
Source1:        audiocpp.pc.in

# Upstream's own packaging patches for the library (from
# packaging/audiocpp-tts/debian/patches, in series order).
Patch0:         demo-voices-optional.patch
Patch1:         no-lfm-d1-omni.patch
Patch2:         supertonic-teratts.patch
Patch3:         tiny-voca-ru.patch
Patch4:         silero-stress.patch
Patch5:         kokoro-ru.patch
Patch6:         silero-tts.patch
Patch7:         piper-phonemes.patch
Patch8:         piper-architectures.patch

BuildRequires:  cmake >= 3.20
BuildRequires:  gcc-c++
BuildRequires:  pkgconf-pkg-config
BuildRequires:  vulkan-loader-devel
BuildRequires:  glslc
BuildRequires:  spirv-headers-devel

# The ggml CPU backends are built per x86-64 instruction-set level.
ExclusiveArch:  x86_64

# The private libraries must not enter the global soname namespace,
# and libaudiocpp's own dependencies on them (same directory, found
# through RUNPATH $ORIGIN) must not become package requirements.
%global __provides_exclude_from %{privdir}/audiocpp/.*
%global __requires_exclude_from %{privdir}/audiocpp/.*

%description
audio.cpp runs speech models (Piper, Kokoro, Supertonic, Pocket TTS,
Kitten TTS and more) on ggml, on the processor or through Vulkan on
the graphics card. This is its C library with ggml and the backends —
one CPU backend per x86-64 instruction-set level, picked at run time,
plus Vulkan — built only with the speech-synthesis model families the
linux-tts Speech Dispatcher module sd_audiocpp has manifests for.

It is a private copy for linux-tts, installed in
%{privdir}/audiocpp; nothing else in the distribution uses it.

%package devel
Summary:        Development files for libaudiocpp-tts
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
The C API header of libaudiocpp-tts (in %{_includedir}/linux-tts), the
library link and the pkg-config file (in %{privdir}/pkgconfig). Set
PKG_CONFIG_PATH to use it, and a RUNPATH to run, as the linux-tts
modules do.

%prep
%autosetup -p1 -n audiocpp-tts-%{version}

%build
# Only the C library (the audiocpp target), with the speech model
# families of upstream's packaging. At most 2 parallel jobs: the
# Vulkan shader translation units run out of memory above that on
# small builders (upstream's packaging notes the same).
%cmake -DCMAKE_BUILD_TYPE=Release \
       -DAUDIOCPP_VERSION=%{version} \
       -DAUDIOCPP_BUILD_C_API=ON \
       -DAUDIOCPP_MODEL_SET=custom \
       -DAUDIOCPP_MODELS='piper_tts;kokoro_tts;supertonic;pocket_tts;pocket_tts_small;kitten_tts;kitten_tts2;tiny_voca;tiny_voca_ru;silero_stress;silero_tts' \
       -DENGINE_ENABLE_VULKAN=ON \
       -DENGINE_ENABLE_CPU_ALL_VARIANTS=ON \
       -DAUDIOCPP_BUILD_NATIVE_MODEL_MANAGER=OFF \
       -DAUDIOCPP_BUILD_SERVER_FRONTENDS=OFF
cmake --build %{_vpath_builddir} --target audiocpp -j2

%install
# Upstream has no install rules for the C library; place the files as
# upstream's packaging does.
install -d %{buildroot}%{privdir}/audiocpp \
           %{buildroot}%{_includedir}/linux-tts \
           %{buildroot}%{privdir}/pkgconfig
cp -P %{_vpath_builddir}/bin/libaudiocpp.so* \
      %{_vpath_builddir}/bin/libggml*.so* \
      %{buildroot}%{privdir}/audiocpp/
install -m 644 include/audiocpp.h %{buildroot}%{_includedir}/linux-tts/
sed -e 's,@LIBDIR@,%{privdir}/audiocpp,' \
    -e 's,@VERSION@,%{version},' \
    %{SOURCE1} > %{buildroot}%{privdir}/pkgconfig/audiocpp.pc

%files
%license LICENSE external/ggml/LICENSE
%{privdir}/audiocpp/libaudiocpp.so.0*
%{privdir}/audiocpp/libggml*.so*

%files devel
%{_includedir}/linux-tts/audiocpp.h
%{privdir}/audiocpp/libaudiocpp.so
%{privdir}/pkgconfig/audiocpp.pc

%changelog
* Thu Dec 24 2026 Boo15mario <boo15mario@users.noreply.github.com> - 0.9.8-1.git20261217.7c0253d
- Initial Fedora packaging: private audio.cpp C library for linux-tts,
  following upstream's packaging/audiocpp-tts (same model set, patches
  and private layout).
