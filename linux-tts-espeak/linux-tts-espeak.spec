%global commit fe4ad0aa63a91d1ba3b90bb634e6aead00cd8aba
%global shortcommit fe4ad0a
%global commitdate 20261215
%global privprefix %{_libdir}/linux-tts/espeak-ng

Name:           linux-tts-espeak
Version:        1.53.0
Release:        1.git%{commitdate}.%{shortcommit}%{?dist}
Summary:        Private espeak-ng master build for the linux-tts speech modules

# espeak-ng is GPL-3.0-or-later (COPYING in the source). This is upstream
# linux-tts's own packaging arrangement (packaging/linux-tts-espeak):
# a private install of an espeak-ng master snapshot, because the
# linux-tts phonemizers need the master-branch dictionary rules (the
# stress mark U+0301) that no released espeak-ng has.
License:        GPL-3.0-or-later
URL:            https://github.com/espeak-ng/espeak-ng

# The GitHub archive of espeak-ng at %%commit, repacked with the
# package name as top directory (the same source as upstream's
# linux-tts-espeak 1.53.0~git20261215.fe4ad0a; the archive's sha256 is
# pinned in upstream's packaging/linux-tts-espeak/release.sha256:
# 86a2f8a98e13f5524542fcf2a89349c2d9f055e71bd5e0290f31505bc40ac16e).
Source0:        linux-tts-espeak-1.53.0.tar.xz

BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  pkgconf-pkg-config

# The private libraries must not enter the global soname namespace:
# the system espeak-ng package provides the same sonames.
%global __provides_exclude_from %{privprefix}/.*
%global __requires_exclude_from %{privprefix}/.*

%description
A private build of espeak-ng master (1.53.0 development snapshot) for
the linux-tts Speech Dispatcher modules (the sd_audiocpp module of the
linux-tts package). It is the phonemizer of the Piper, Kokoro and
other audio.cpp voices: its dictionaries honour the stress marks the
linux-tts text pipeline produces.

Everything installs under %{privprefix} — library, tools,
headers and espeak-ng-data — apart from the distribution's
espeak-ng, which it neither replaces nor conflicts with.

%package devel
Summary:        Development files for linux-tts-espeak
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Headers, the pkg-config file and the library link of
linux-tts-espeak, in the private directory %{privprefix}. The
linux-tts modules are built against these with the private
pkg-config directory on PKG_CONFIG_PATH.

%prep
%autosetup -p1

%build
# All under the private prefix, as in upstream's packaging: the
# compiled-in data path is then right without a setting, and the tools
# find the library through RUNPATH $ORIGIN/../lib. Only the shared
# library is built; async, MBROLA, pcaudiolib, sonic and speech-player
# support stay off, as upstream has them.
%cmake -DCMAKE_INSTALL_PREFIX=%{privprefix} \
       -DCMAKE_INSTALL_LIBDIR=lib \
       -DBUILD_SHARED_LIBS=ON \
       -DENABLE_TESTS=OFF \
       -DUSE_ASYNC=OFF \
       -DUSE_MBROLA=OFF \
       -DUSE_LIBPCAUDIO=OFF \
       -DUSE_LIBSONIC=OFF \
       -DUSE_SPEECHPLAYER=OFF \
       -DCMAKE_INSTALL_RPATH='$ORIGIN/../lib'
%cmake_build

%install
%cmake_install

%files
%license COPYING
%{privprefix}/bin/
%{privprefix}/lib/libespeak-ng.so.1*
%{privprefix}/share/

%files devel
%{privprefix}/include/
%{privprefix}/lib/libespeak-ng.so
%{privprefix}/lib/pkgconfig/

%changelog
* Thu Dec 24 2026 Boo15mario <boo15mario@users.noreply.github.com> - 1.53.0-1.git20261215.fe4ad0a
- Initial Fedora packaging: private espeak-ng master snapshot for
  linux-tts, following upstream's packaging/linux-tts-espeak.
