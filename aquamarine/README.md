# aquamarine — packaging for Access OS

RPM packaging of aquamarine 0.16.0 for the Access OS COPR
(boo15mario/access-os), part of the Hyprland stack packaged by
Boo15mario for the Access OS WM edition (Fedora track). Spec adapted
from the nett00n/hyprland COPR packaging
(github.com/nett00n/hyprland-copr), reset to Release 1 with the
maintainer blocks replaced.

- Role: Rendering/backend library Hyprland is built on (DRM/KMS, Wayland, headless backends).
- Spec: `aquamarine.spec`; `.copr/Makefile` is the make_srpm entry point.
- Upstream: https://github.com/hyprwm/aquamarine (tag v0.16.0)
- Source (NOT committed to git; recorded here):
  - aquamarine-0.16.0.tar.gz — 125,116 bytes —
    sha256 42339c3096c9de6582c0d71bc86b7e63334a3faf6a2b917d385ad093caf66c3c
- Build route: build the SRPM locally (Fedora 45 chroot), then
  `copr-cli build -r fedora-45-x86_64 boo15mario/access-os <srpm>`.
  Builds inside the boo15mario/access-os COPR project resolve the
  rest of the Hypr stack from the same project, so packages land in
  dependency order (see HYPRLAND-NOTES.md in the WM work notes).
