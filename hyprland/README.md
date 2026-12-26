# hyprland — packaging for Access OS

RPM packaging of hyprland 0.57.2 for the Access OS COPR
(boo15mario/access-os), part of the Hyprland stack packaged by
Boo15mario for the Access OS WM edition (Fedora track). Spec adapted
from the nett00n/hyprland COPR packaging
(github.com/nett00n/hyprland-copr), reset to Release 1 with the
maintainer blocks replaced.

- Role: The Hyprland compositor (0.57 line: Lua configuration only, hyprland.conf is no longer read).
- Spec: `hyprland.spec`; `.copr/Makefile` is the make_srpm entry point.
- Upstream: https://github.com/hyprwm/Hyprland (tag v0.57.2)
- Source (NOT committed to git; recorded here):
  - hyprland-0.57.2.tar.gz — 51,144,430 bytes —
    sha256 0cdb163cb560bef78b24a9b54d23a5ebe96028a614eb215ea13ecfcc82d305fb
- Build route: build the SRPM locally (Fedora 45 chroot), then
  `copr-cli build -r fedora-45-x86_64 boo15mario/access-os <srpm>`.
  Builds inside the boo15mario/access-os COPR project resolve the
  rest of the Hypr stack from the same project, so packages land in
  dependency order (see HYPRLAND-NOTES.md in the WM work notes).
