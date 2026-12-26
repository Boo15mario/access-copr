# hyprland-protocols — packaging for Access OS

RPM packaging of hyprland-protocols 0.8.0 for the Access OS COPR
(boo15mario/access-os), part of the Hyprland stack packaged by
Boo15mario for the Access OS WM edition (Fedora track). Spec adapted
from the nett00n/hyprland COPR packaging
(github.com/nett00n/hyprland-copr), reset to Release 1 with the
maintainer blocks replaced.

- Role: Hyprland's Wayland protocol extensions (data files).
- Spec: `hyprland-protocols.spec`; `.copr/Makefile` is the make_srpm entry point.
- Upstream: https://github.com/hyprwm/hyprland-protocols (tag v0.8.0)
- Source (NOT committed to git; recorded here):
  - hyprland-protocols-0.8.0.tar.gz — 12,311 bytes —
    sha256 e41ab206d89259fdf2059fdc523c39133e23ed9efa8b0ef0de9aeed61be96e72
- Build route: build the SRPM locally (Fedora 45 chroot), then
  `copr-cli build -r fedora-45-x86_64 boo15mario/access-os <srpm>`.
  Builds inside the boo15mario/access-os COPR project resolve the
  rest of the Hypr stack from the same project, so packages land in
  dependency order (see HYPRLAND-NOTES.md in the WM work notes).
