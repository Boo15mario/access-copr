# hypridle — packaging for Access OS

RPM packaging of hypridle 0.1.8 for the Access OS COPR
(boo15mario/access-os), part of the Hyprland stack packaged by
Boo15mario for the Access OS WM edition (Fedora track). Spec adapted
from the nett00n/hyprland COPR packaging
(github.com/nett00n/hyprland-copr), reset to Release 1 with the
maintainer blocks replaced.

- Role: Hyprland's idle daemon (ext-idle-notify based); drives idle timeouts and locking in the WM edition.
- Spec: `hypridle.spec`; `.copr/Makefile` is the make_srpm entry point.
- Upstream: https://github.com/hyprwm/hypridle (tag v0.1.8)
- Source (NOT committed to git; recorded here):
  - hypridle-0.1.8.tar.gz — 19,972 bytes —
    sha256 08703613cc33cc796c2179bcaa6076e8618113f67b938daaf7535f90c7d39595
- Build route: build the SRPM locally (Fedora 45 chroot), then
  `copr-cli build -r fedora-45-x86_64 boo15mario/access-os <srpm>`.
  Builds inside the boo15mario/access-os COPR project resolve the
  rest of the Hypr stack from the same project, so packages land in
  dependency order (see HYPRLAND-NOTES.md in the WM work notes).
