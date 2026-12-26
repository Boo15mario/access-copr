# hyprlang — packaging for Access OS

RPM packaging of hyprlang 0.6.8 for the Access OS COPR
(boo15mario/access-os), part of the Hyprland stack packaged by
Boo15mario for the Access OS WM edition (Fedora track). Spec adapted
from the nett00n/hyprland COPR packaging
(github.com/nett00n/hyprland-copr), reset to Release 1 with the
maintainer blocks replaced.

- Role: Configuration language library (still used by hyprcursor/hypridle and parts of the stack).
- Spec: `hyprlang.spec`; `.copr/Makefile` is the make_srpm entry point.
- Upstream: https://github.com/hyprwm/hyprlang (tag v0.6.8)
- Source (NOT committed to git; recorded here):
  - hyprlang-0.6.8.tar.gz — 63,562 bytes —
    sha256 d10a0778b646e04d83e8b90cc0f764fb96958c01a15c3c0678d95a40fc647ed5
- Build route: build the SRPM locally (Fedora 45 chroot), then
  `copr-cli build -r fedora-45-x86_64 boo15mario/access-os <srpm>`.
  Builds inside the boo15mario/access-os COPR project resolve the
  rest of the Hypr stack from the same project, so packages land in
  dependency order (see HYPRLAND-NOTES.md in the WM work notes).
