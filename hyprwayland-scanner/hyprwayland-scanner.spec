
Name:           hyprwayland-scanner
Version:        0.4.6
Release:        1%{?dist}
Summary:        A Wayland scanner replacement for Hypr projects
License:        BSD-3-Clause
URL:            https://github.com/hyprwm/hyprwayland-scanner
Source0:        https://github.com/hyprwm/hyprwayland-scanner/archive/refs/tags/v0.4.6.tar.gz#/hyprwayland-scanner-0.4.6.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  ninja-build
BuildRequires:  pkgconfig(pugixml)



%description
hyprwayland-scanner is a Wayland protocol scanner / code generatorused
by the Hypr ecosystem to generate C++ protocol bindings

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
%{_bindir}/hyprwayland-scanner

%package devel
Summary:        Development files for A Wayland scanner replacement for Hypr projects
Requires:       %{name} = %{version}-%{release}

%description devel
Development files for hyprwayland-scanner.

%files devel
%{_libdir}/cmake/hyprwayland-scanner/
%{_libdir}/pkgconfig/hyprwayland-scanner.pc

%changelog
* Sat Dec 26 2026 Boo15mario <boo15mario@users.noreply.github.com> - 0.4.6-1
- Initial package of hyprwayland-scanner 0.4.6 for the Access OS COPR
  (Hyprland stack packaged by Boo15mario; spec adapted from
  the nett00n/hyprland COPR packaging).
