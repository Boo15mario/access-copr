# glaze-v7 — packaging for Access OS

RPM packaging of glaze-v7 7.9.1 for the Access OS COPR
(boo15mario/access-os), part of the Hyprland stack packaged by
Boo15mario for the Access OS WM edition (Fedora track). Spec adapted
from the nett00n/hyprland COPR packaging
(github.com/nett00n/hyprland-copr), reset to Release 1 with the
maintainer blocks replaced.

- Role: Header-only JSON library, v7 line, required by Hyprland 0.57 (glaze_DIR is pointed at this package by the hyprland spec).
- Spec: `glaze-v7.spec`; `.copr/Makefile` is the make_srpm entry point.
- Upstream: https://github.com/stephenberry/glaze (tag v7.9.1)
- Source (NOT committed to git; recorded here):
  - glaze-v7-7.9.1.tar.gz — 1,840,415 bytes —
    sha256 d6dee391276f5375672c35d06058e4fd8f1f30f62bae163a004b3bd13a4e2ae3
- Build route: build the SRPM locally (Fedora 45 chroot), then
  `copr-cli build -r fedora-45-x86_64 boo15mario/access-os <srpm>`.
  Builds inside the boo15mario/access-os COPR project resolve the
  rest of the Hypr stack from the same project, so packages land in
  dependency order (see HYPRLAND-NOTES.md in the WM work notes).
