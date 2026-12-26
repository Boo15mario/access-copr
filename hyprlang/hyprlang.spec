
Name:           hyprlang
Version:        0.6.8
Release:        2%{?dist}
Summary:        The hypr configuration language library
License:        BSD-3-Clause
URL:            https://github.com/hyprwm/hyprlang
Source0:        https://github.com/hyprwm/hyprlang/archive/refs/tags/v0.6.8.tar.gz#/hyprlang-0.6.8.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  hyprutils-devel
BuildRequires:  ninja-build




%description
hyprlang is the official implementation library for the hypr configuration
language

Packaged for Access OS (boo15mario/access-os COPR).
Spec adapted from the nett00n/hyprland COPR packaging
(github.com/nett00n/hyprland-copr).
%prep
%autosetup -p1

%build
%cmake
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%{_libdir}/libhyprlang.so*

%package devel
Summary:        Development files for The hypr configuration language library
Requires:       %{name} = %{version}-%{release}

%description devel
Development files for hyprlang.

%files devel
%{_includedir}/hyprlang.hpp
%{_libdir}/pkgconfig/hyprlang.pc

%changelog
* Sat Dec 26 2026 Boo15mario <boo15mario@users.noreply.github.com> - 0.6.8-2
- Rebuild against our own hyprutils 0.14.5. The -1 build ran in
  parallel with the hyprutils build, so its buildroot resolved
  hyprutils-devel from Fedora (0.7.1, libhyprutils.so.6) and the
  resulting binary could not be installed alongside our stack.

* Sat Dec 26 2026 Boo15mario <boo15mario@users.noreply.github.com> - 0.6.8-1
- Initial package of hyprlang 0.6.8 for the Access OS COPR
  (Hyprland stack packaged by Boo15mario; spec adapted from
  the nett00n/hyprland COPR packaging).
