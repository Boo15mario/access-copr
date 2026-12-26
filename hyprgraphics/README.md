# hyprgraphics — packaging for Access OS

RPM packaging of hyprgraphics 0.8.0 for the Access OS COPR
(boo15mario/access-os), part of the Hyprland stack packaged by
Boo15mario for the Access OS WM edition (Fedora track). Spec adapted
from the nett00n/hyprland COPR packaging
(github.com/nett00n/hyprland-copr), reset to Release 1 with the
maintainer blocks replaced.

- Role: Graphics utility library (image loading) for the Hypr ecosystem.
- Spec: `hyprgraphics.spec`; `.copr/Makefile` is the make_srpm entry point.
- Upstream: https://github.com/hyprwm/hyprgraphics (tag v0.8.0)
- Source (NOT committed to git; recorded here):
  - hyprgraphics-0.8.0.tar.gz — 479,033 bytes —
    sha256 5e460b1d9750b5345d4a8510bcbe91c89d30489c7f8ca29787a980d88874cd91
- Build route: build the SRPM locally (Fedora 45 chroot), then
  `copr-cli build -r fedora-45-x86_64 boo15mario/access-os <srpm>`.
  Builds inside the boo15mario/access-os COPR project resolve the
  rest of the Hypr stack from the same project, so packages land in
  dependency order (see HYPRLAND-NOTES.md in the WM work notes).
