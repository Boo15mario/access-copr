%global debug_package %{nil}

Name:           glaze-v7
Version:        7.9.1
Release:        1%{?dist}
Summary:        Compat build of glaze 7.x for consumers pinned below 8.0
License:        MIT
URL:            https://github.com/stephenberry/glaze
Source0:        https://github.com/stephenberry/glaze/archive/refs/tags/v7.9.1.tar.gz#/glaze-v7-7.9.1.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  libasan
BuildRequires:  libubsan
BuildRequires:  ninja-build



%description
One of the fastest JSON libraries in the world. Glaze reads and
writes from object memory, simplifying interfaces and offering incredible
performance

Compat build of glaze 7.x, installed to versioned paths alongside the
main glaze package, for consumers that pin below glaze 8.0 (e.g.
Hyprland's find_package(glaze 7...<8)).

Packaged for Access OS (boo15mario/access-os COPR).
Spec adapted from the nett00n/hyprland COPR packaging
(github.com/nett00n/hyprland-copr).

%changelog
* Sat Dec 26 2026 Boo15mario <boo15mario@users.noreply.github.com> - 7.9.1-1
- Initial package of glaze-v7 7.9.1 for the Access OS COPR
  (Hyprland stack packaged by Boo15mario; spec adapted from
  the nett00n/hyprland COPR packaging).
