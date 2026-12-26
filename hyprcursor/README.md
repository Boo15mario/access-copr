# hyprcursor — packaging for Access OS

RPM packaging of hyprcursor 0.1.14 for the Access OS COPR
(boo15mario/access-os), part of the Hyprland stack packaged by
Boo15mario for the Access OS WM edition (Fedora track). Spec adapted
from the nett00n/hyprland COPR packaging
(github.com/nett00n/hyprland-copr), reset to Release 1 with the
maintainer blocks replaced.

- Role: Hyprland cursor format library and toolkit.
- Spec: `hyprcursor.spec`; `.copr/Makefile` is the make_srpm entry point.
- Upstream: https://github.com/hyprwm/hyprcursor (tag v0.1.14)
- Source (NOT committed to git; recorded here):
  - hyprcursor-0.1.14.tar.gz — 28,607 bytes —
    sha256 f835995a1225ab169723d5e4e7510e31231dbb3048c4da6de6f6a51794e4cb38
- Build route: build the SRPM locally (Fedora 45 chroot), then
  `copr-cli build -r fedora-45-x86_64 boo15mario/access-os <srpm>`.
  Builds inside the boo15mario/access-os COPR project resolve the
  rest of the Hypr stack from the same project, so packages land in
  dependency order (see HYPRLAND-NOTES.md in the WM work notes).
