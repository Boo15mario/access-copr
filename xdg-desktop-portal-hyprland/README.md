# xdg-desktop-portal-hyprland — packaging for Access OS

RPM packaging of xdg-desktop-portal-hyprland 1.5.0 for the Access OS COPR
(boo15mario/access-os), part of the Hyprland stack packaged by
Boo15mario for the Access OS WM edition (Fedora track). Spec adapted
from the nett00n/hyprland COPR packaging
(github.com/nett00n/hyprland-copr), reset to Release 1 with the
maintainer blocks replaced.

- Role: xdg-desktop-portal backend for Hyprland (screencast/screenshot sharing).
- Spec: `xdg-desktop-portal-hyprland.spec`; `.copr/Makefile` is the make_srpm entry point.
- Upstream: https://github.com/hyprwm/xdg-desktop-portal-hyprland (tag v1.5.0)
- Source (NOT committed to git; recorded here):
  - xdg-desktop-portal-hyprland-1.5.0.tar.gz — 78,251 bytes —
    sha256 8f9eddad706b0bbca2dc24f9894e07969ec5aed163249d6eac3932cfaf38e6a9
- Build route: build the SRPM locally (Fedora 45 chroot), then
  `copr-cli build -r fedora-45-x86_64 boo15mario/access-os <srpm>`.
  Builds inside the boo15mario/access-os COPR project resolve the
  rest of the Hypr stack from the same project, so packages land in
  dependency order (see HYPRLAND-NOTES.md in the WM work notes).
