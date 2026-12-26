%global audiocpp_ver 0.9.8

Name:           linux-tts
Version:        0.1.3
Release:        1%{?dist}
Summary:        Speech Dispatcher module for audio.cpp voices (Kokoro, Piper GGUF, Pocket, …)

License:        GPL-3.0-or-later
URL:            https://github.com/gtubolcev/linux-tts
Source0:        linux-tts-0.1.3.tar.xz

# Fedora installs Speech Dispatcher modules in %%{_libdir}, not
# %%{_prefix}/lib: use libdir for the module directory.
Patch0:         linux-tts-module-dir.patch

BuildRequires:  meson
BuildRequires:  gcc
BuildRequires:  pkgconf-pkg-config
BuildRequires:  glib2-devel
BuildRequires:  json-glib-devel
BuildRequires:  speech-dispatcher-devel >= 0.12
BuildRequires:  libsonic-devel
BuildRequires:  pcre2-devel
BuildRequires:  linux-tts-espeak-devel
BuildRequires:  libaudiocpp-tts-devel
BuildRequires:  python3
# For the module-protocol test in %%check (the Python speechd client).
BuildRequires:  python3-speechd

# sd_audiocpp is built against the private libaudiocpp (no stable
# ABI: the exact version, as in upstream's packaging).
Requires:       libaudiocpp-tts%{?_isa} = %{audiocpp_ver}
Requires:       linux-tts-espeak%{?_isa}
Requires:       %{name}-kokoro-data = %{version}-%{release}
Requires:       speech-dispatcher >= 0.12
# Loaded with dlopen at run time for the languages other than Russian
# (upstream's packaging depends on it the same way).
Requires:       libzyphra-textnorm-tts
# The Kokoro voice itself (a separate, opt-in model package).
Recommends:     audiocpp-tts-model-kokoro-mul

# The only engines built here are the audio.cpp ones, which are
# x86_64-only (the ggml CPU backends of libaudiocpp-tts).
ExclusiveArch:  x86_64

# sd_audiocpp links the private libaudiocpp, whose soname (with its
# AUDIOCPP_0 symbol version) the provider package deliberately keeps
# out of the global namespace; the explicit Requires above names the
# package instead. (espeak-ng is reached through the guard library,
# which dlopens it, so it generates no requirement at all.)
%global __requires_exclude ^libaudiocpp\\.so\\..*$
# The private libraries of this package (the espeak guard and
# liblinux-tts-text, both dlopen'ed by fixed path) stay private too.
%global __provides_exclude_from %{_libdir}/linux-tts/.*

%description
linux-tts plugs local neural voices into Speech Dispatcher, so Orca,
Firefox, spd-say and everything else that speaks through Speech
Dispatcher can use them. The voices run locally, on the CPU or the
graphics card; text is never sent anywhere.

This package is the sd_audiocpp module: the speech models of
audio.cpp in GGUF form — Kokoro, Piper, Supertonic, Pocket TTS and
Kitten TTS — loaded with the first message and freed after some
minutes without speech. A model is a directory with an audiocpp.ini
in /usr/share/audiocpp-tts or ~/.local/share/audiocpp-tts; the
Kokoro-82M multilingual model is the audiocpp-tts-model-kokoro-mul
package. The synthesizer "audiocpp-vulkan-rs" (the same module, its
own settings) runs the models through Vulkan.

Settings are in /etc/speech-dispatcher/modules/audiocpp.conf. To use
the module, add it to Speech Dispatcher and choose it, for example in
~/.config/speech-dispatcher/speechd.conf:

  AddModule "audiocpp" "sd_audiocpp" "audiocpp.conf"
  DefaultModule audiocpp

or select the "audiocpp" synthesizer in Orca's voice settings. The
distribution's default module is not changed by installing this
package.

Upstream removed the standalone sherpa-onnx, Vosk, ONNX-Kokoro,
TeraTTS and Silero modules in v0.1.3; none were built here before.
The Kokoro and TeraTTS frontends within sd_audiocpp remain enabled
through the espeak-ng and json-glib build dependencies.

%package kokoro-data
Summary:        Phoneme data of the Kokoro voices for linux-tts
BuildArch:      noarch
Requires:       linux-tts-espeak%{?_isa}

%description kokoro-data
The data sd_audiocpp needs to turn text into Kokoro phonemes: the
espeak-ng data with the dictionary that honours stress marks
(ru-kokoro, compiled from the linux-tts-espeak master rules) and the
misaki English dictionaries, in /usr/share/speech-dispatcher-kokoro.
Installed by the linux-tts package, not on its own.

%package text
Summary:        Text pipeline of linux-tts for other Speech Dispatcher modules

%description text
A private library (liblinux-tts-text.so.0 in %{_libdir}/linux-tts)
with the text stages of the linux-tts voices — normalization, stress
marks and homographs — for Speech Dispatcher modules of other
engines that load it. Nothing in this package set needs it yet; it
is what upstream builds from the same sources.

%prep
%autosetup -p1

%build
# The private pkg-config files of linux-tts-espeak-devel and
# libaudiocpp-tts-devel; sd_audiocpp then gets their libdirs as
# RUNPATH, as in upstream's packaging.
export PKG_CONFIG_PATH=%{_libdir}/linux-tts/pkgconfig:%{_libdir}/linux-tts/espeak-ng/lib/pkgconfig
# Only the audio.cpp engine (see %%description); the Russian text
# normalizer rn is built in (libpcre2), zyphra-textnorm is dlopen'ed.
%meson -Daudiocpp=enabled
%meson_build

%install
%meson_install
# The unversioned linker symlinks of the two private libraries are
# build-time only (the guard is linked by soname, the text library is
# dlopen-ed by soname); upstream packaging does not ship them either.
rm -f %{buildroot}%{_libdir}/linux-tts/libespeak-guard.so \
      %{buildroot}%{_libdir}/linux-tts/liblinux-tts-text.so

%check
%meson_test

%files
%license LICENSE
%{_libdir}/speech-dispatcher-modules/sd_audiocpp
%{_libdir}/speech-dispatcher-modules/sd_audiocpp-vulkan-rs
%{_libdir}/speech-dispatcher-modules/tts-normalize
%{_libdir}/linux-tts/libespeak-guard.so.0*
%config(noreplace) %{_sysconfdir}/speech-dispatcher/modules/audiocpp.conf
%config(noreplace) %{_sysconfdir}/speech-dispatcher/modules/audiocpp-vulkan-rs.conf
%{_datadir}/speech-dispatcher-audiocpp/
%{_datadir}/speech-dispatcher-modules/
%{_datadir}/linux-tts-ruaccent-installer/

%files kokoro-data
%{_datadir}/speech-dispatcher-kokoro/

%files text
%{_libdir}/linux-tts/liblinux-tts-text.so.0*

%changelog
* Sat Dec 26 2026 Boo15mario <boo15mario@users.noreply.github.com> - 0.1.3-1
- Update to upstream v0.1.3 and remove obsolete standalone engine options
- Preserve the audio.cpp module, Kokoro data and private text pipeline

* Thu Dec 24 2026 Boo15mario <boo15mario@users.noreply.github.com> - 0.1.2-1
- Initial Fedora packaging of linux-tts: the sd_audiocpp module only
  (the engine whose pipeline is proven on Fedora), built from the
  upstream v0.1.2 source against the private linux-tts-espeak and
  libaudiocpp-tts packages, following upstream's own packaging.
