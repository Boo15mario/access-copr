
Name:           hyprgraphics
Version:        0.8.0
Release:        1%{?dist}
Summary:        Small C++ library for graphics utilities across the Hypr ecosystem
License:        BSD-3-Clause
URL:            https://github.com/hyprwm/hyprgraphics
Source0:        https://github.com/hyprwm/hyprgraphics/archive/refs/tags/v0.8.0.tar.gz#/hyprgraphics-0.8.0.tar.gz

BuildRequires:  cmake
BuildRequires:  file-devel
BuildRequires:  gcc-c++
BuildRequires:  giflib-devel
BuildRequires:  hyprutils-devel
BuildRequires:  librsvg2-devel
BuildRequires:  mesa-libGL-devel
BuildRequires:  mesa-libGLES-devel
BuildRequires:  ninja-build
BuildRequires:  pango-devel
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libwebp)
BuildRequires:  pkgconfig(pixman-1)




%description
hyprgraphics is a small C++ library used across the Hypr* ecosystem for
graphics-related utilities such as image loading and color management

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
%{_libdir}/libhyprgraphics.so*

%package devel
Summary:        Development files for Small C++ library for graphics utilities across the Hypr ecosystem
Requires:       %{name} = %{version}-%{release}

%description devel
Development files for hyprgraphics.

%files devel
%{_includedir}/hyprgraphics/
%{_libdir}/pkgconfig/hyprgraphics.pc

%changelog
* Sat Dec 26 2026 Boo15mario <boo15mario@users.noreply.github.com> - 0.8.0-1
- Initial package of hyprgraphics 0.8.0 for the Access OS COPR
  (Hyprland stack packaged by Boo15mario; spec adapted from
  the nett00n/hyprland COPR packaging).
