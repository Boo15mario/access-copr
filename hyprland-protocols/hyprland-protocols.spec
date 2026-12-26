%global debug_package %{nil}

Name:           hyprland-protocols
Version:        0.8.0
Release:        1%{?dist}
Summary:        Wayland protocol extensions for Hyprland
License:        BSD-3-Clause
URL:            https://github.com/hyprwm/hyprland-protocols
Source0:        https://github.com/hyprwm/hyprland-protocols/archive/refs/tags/v0.8.0.tar.gz#/hyprland-protocols-0.8.0.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  ninja-build



%description
hyprland-protocols

Wayland protocol extensions for Hyprland.

This repository exists in an effort to bridge the gap between Hyprland
and KDE/Gnome's functionality, as well as allow apps for some extra neat
functionality under Hyprland.

Since wayland-protocols is slow to change (on top of Hyprland not being
allowed to contribute), we have to maintain a set of protocols Hyprland
uses to plumb some things / add some useful features.

Some of the protocols here also do not belong in w-p, as they are specific
to Hyprland.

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

%package devel
Summary:        Development files for Wayland protocol extensions for Hyprland
Requires:       %{name} = %{version}-%{release}

%description devel
Development files for hyprland-protocols.

%files devel
%{_datadir}/%{name}/
%{_datadir}/pkgconfig/%{name}.pc

%changelog
* Sat Dec 26 2026 Boo15mario <boo15mario@users.noreply.github.com> - 0.8.0-1
- Initial package of hyprland-protocols 0.8.0 for the Access OS COPR
  (Hyprland stack packaged by Boo15mario; spec adapted from
  the nett00n/hyprland COPR packaging).
