Name:           hypr-access-announcer
Version:        0.1.0
Release:        1%{?dist}
Summary:        Hyprland plugin that speaks focus and workspace changes
License:        BSD-3-Clause
URL:            https://github.com/Boo15mario/hypr-access
Source0:        https://github.com/Boo15mario/hypr-access/archive/refs/tags/v%{version}.tar.gz#/hypr-access-announcer-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  hyprland-devel
BuildRequires:  ninja-build
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(speech-dispatcher)
Requires:       hyprland
Requires:       speech-dispatcher

%description
hypr-access-announcer is a Hyprland 0.57.2 plugin from the hypr-access
project (compositor-level accessibility for Hyprland). It speaks
window-focus changes and workspace switches through speech-dispatcher
(a persistent libspeechd connection, or the spd-say binary), covering
compositor state that a session screen reader cannot see on its own.

Hyprland plugins are ABI-tied to the exact Hyprland build they are
compiled against -- the loader verifies a hash composed from the
Hyprland headers. This package is built in the same COPR as the
Access OS Hyprland 0.57.2 it loads into, so the hash matches by
construction.

Packaged for Access OS (boo15mario/access-os COPR).

%prep
%autosetup -p1 -n hypr-access-%{version}

%build
%cmake
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%dir %{_libdir}/hypr-access
%{_libdir}/hypr-access/hypr-access-announcer.so

%changelog
* Tue Dec 29 2026 Boo15mario <boo15mario@users.noreply.github.com> - 0.1.0-1
- Initial package of hypr-access-announcer 0.1.0 for the Access OS
  COPR. Source: Boo15mario/hypr-access v0.1.0 (e571c3f). Built
  against this COPR's hyprland-devel (Hyprland 0.57.2) so the
  plugin loader's header hash matches the shipped compositor.
  This packaged route replaces hyprpm on Access OS images, which
  ship hyprpm without git, a toolchain, or headers.
