# hyprtoolkit — packaging for Access OS

RPM packaging of hyprtoolkit 0.8.0 for the Access OS COPR
(boo15mario/access-os), part of the Hyprland stack packaged by
Boo15mario for the Access OS WM edition (Fedora track). Spec adapted
from the nett00n/hyprland COPR packaging
(github.com/nett00n/hyprland-copr), reset to Release 1 with the
maintainer blocks replaced.

- Role: C++ Wayland GUI toolkit for the Hypr ecosystem. Added after
  the initial 12-package stack because xdg-desktop-portal-hyprland
  1.5.0 has a hard BuildRequires on hyprtoolkit-devel (its first
  COPR build failed on exactly that) — it is a required part of
  the stack, not an optional extra.
- Spec: `hyprtoolkit.spec`; `.copr/Makefile` is the make_srpm entry point.
- Upstream: https://github.com/hyprwm/hyprtoolkit (tag v0.8.0)
- Source (NOT committed to git; recorded here):
  - hyprtoolkit-0.8.0.tar.gz — 1,694,489 bytes —
    sha256 9dc546ec22210bd0a3a3b4b0dff9418fd322ab63b9a8f6205e81fef302e1b8f3
- Build route: build the SRPM locally (Fedora 45 chroot), then
  `copr-cli build -r fedora-45-x86_64 boo15mario/access-os <srpm>`.
  Builds inside the boo15mario/access-os COPR project resolve the
  rest of the Hypr stack from the same project, so packages land in
  dependency order (see HYPRLAND-NOTES.md in the WM work notes).
