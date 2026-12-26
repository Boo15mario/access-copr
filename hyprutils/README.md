# hyprutils — packaging for Access OS

RPM packaging of hyprutils 0.14.5 for the Access OS COPR
(boo15mario/access-os), part of the Hyprland stack packaged by
Boo15mario for the Access OS WM edition (Fedora track). Spec adapted
from the nett00n/hyprland COPR packaging
(github.com/nett00n/hyprland-copr), reset to Release 1 with the
maintainer blocks replaced.

- Role: Base utility library for the whole Hypr ecosystem; everything else builds on it.
- Spec: `hyprutils.spec`; `.copr/Makefile` is the make_srpm entry point.
- Upstream: https://github.com/hyprwm/hyprutils (tag v0.14.5)
- Source (NOT committed to git; recorded here):
  - hyprutils-0.14.5.tar.gz — 104,332 bytes —
    sha256 99003c2402a7be3a1bc0895e2b19cd9d177a5d995e42f649343245a4c49373cb
- Build route: build the SRPM locally (Fedora 45 chroot), then
  `copr-cli build -r fedora-45-x86_64 boo15mario/access-os <srpm>`.
  Builds inside the boo15mario/access-os COPR project resolve the
  rest of the Hypr stack from the same project, so packages land in
  dependency order (see HYPRLAND-NOTES.md in the WM work notes).
