# hyprwayland-scanner — packaging for Access OS

RPM packaging of hyprwayland-scanner 0.4.6 for the Access OS COPR
(boo15mario/access-os), part of the Hyprland stack packaged by
Boo15mario for the Access OS WM edition (Fedora track). Spec adapted
from the nett00n/hyprland COPR packaging
(github.com/nett00n/hyprland-copr), reset to Release 1 with the
maintainer blocks replaced.

- Role: Wayland protocol scanner used to build the Hypr stack (build-time tool).
- Spec: `hyprwayland-scanner.spec`; `.copr/Makefile` is the make_srpm entry point.
- Upstream: https://github.com/hyprwm/hyprwayland-scanner (tag v0.4.6)
- Source (NOT committed to git; recorded here):
  - hyprwayland-scanner-0.4.6.tar.gz — 11,509 bytes —
    sha256 05f55fd1a20d8ca81b5030980fdb7c87147749230145bdb3745af2741d617f5c
- Build route: build the SRPM locally (Fedora 45 chroot), then
  `copr-cli build -r fedora-45-x86_64 boo15mario/access-os <srpm>`.
  Builds inside the boo15mario/access-os COPR project resolve the
  rest of the Hypr stack from the same project, so packages land in
  dependency order (see HYPRLAND-NOTES.md in the WM work notes).
