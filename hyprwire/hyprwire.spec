
Name:           hyprwire
Version:        0.3.1
Release:        1%{?dist}
Summary:        A fast and consistent wire protocol for IPC
License:        BSD-3-Clause
URL:            https://github.com/hyprwm/hyprwire
Source0:        https://github.com/hyprwm/hyprwire/archive/refs/tags/v0.3.1.tar.gz#/hyprwire-0.3.1.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  hyprutils-devel
BuildRequires:  ninja-build
BuildRequires:  pkgconfig(libffi)
BuildRequires:  pkgconfig(pugixml)




%description
A fast and consistent wire protocol for IPC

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
%{_bindir}/hyprwire-scanner
%{_libdir}/libhyprwire.so*

%package devel
Summary:        Development files for A fast and consistent wire protocol for IPC
Requires:       %{name} = %{version}-%{release}

%description devel
Development files for hyprwire.

%files devel
%{_includedir}/hyprwire/
%{_libdir}/cmake/hyprwire-scanner/
%{_libdir}/pkgconfig/hyprwire-scanner.pc
%{_libdir}/pkgconfig/hyprwire.pc

%changelog
* Sat Dec 26 2026 Boo15mario <boo15mario@users.noreply.github.com> - 0.3.1-1
- Initial package of hyprwire 0.3.1 for the Access OS COPR
  (Hyprland stack packaged by Boo15mario; spec adapted from
  the nett00n/hyprland COPR packaging).
