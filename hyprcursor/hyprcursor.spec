
Name:           hyprcursor
Version:        0.1.14
Release:        1%{?dist}
Summary:        A library and toolkit for the Hyprland cursor format
License:        BSD-3-Clause
URL:            https://github.com/hyprwm/hyprcursor
Source0:        https://github.com/hyprwm/hyprcursor/archive/refs/tags/v0.1.14.tar.gz#/hyprcursor-0.1.14.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  hyprlang-devel
BuildRequires:  ninja-build
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(librsvg-2.0)
BuildRequires:  pkgconfig(libzip)
BuildRequires:  pkgconfig(tomlplusplus)




%description
The hyprland cursor format, library and utilities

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
%doc README.md
%license LICENSE
%{_bindir}/hyprcursor-util
%{_libdir}/libhyprcursor.so*

%package devel
Summary:        Development files for A library and toolkit for the Hyprland cursor format
Requires:       %{name} = %{version}-%{release}

%description devel
Development files for hyprcursor.

%files devel
%{_includedir}/hyprcursor.hpp
%{_includedir}/hyprcursor/
%{_libdir}/pkgconfig/hyprcursor.pc

%changelog
* Sat Dec 26 2026 Boo15mario <boo15mario@users.noreply.github.com> - 0.1.14-1
- Initial package of hyprcursor 0.1.14 for the Access OS COPR
  (Hyprland stack packaged by Boo15mario; spec adapted from
  the nett00n/hyprland COPR packaging).
