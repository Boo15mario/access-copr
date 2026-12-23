# access-os-branding

Fedora packaging for the Access OS branding package: the os-release
identity (staged copy), the Fedora Remix legal notice, the Access OS
logo artwork, the Access OS wallpaper set with GNOME background
metadata, and the GDM theme (the Braille Dots wallpaper as the login
screen background, set with a dconf keyfile for the gdm user).

Current version: 1.1-1 (2026-12-23).

Source tarball: access-os-branding-1.1.tar.gz
sha256: d8be6cf3bc267d5aaf4acd751ab727c5e57ce594ccbcf9182049a3c6d0dd2c32

The tarball is assembled from the Access OS branding staging — the
wallpaper payload is the same set the Tumbleweed edition's
access-os-branding 1.1 ships (dark, light, Sound Rings, Braille
Dots, Waveform, plus the gnome-background-properties metadata). Per
this repo's convention the tarball itself is not committed; its
sha256 is recorded above.

Build status (2026-12-23): COPR submission is blocked by the
fedora-45 buildsrpm bootstrap failure (libcap.so.2) that is
breaking every COPR build for this project. Until COPR heals, the
package is built locally and carried in the image build's local
repo (the Build 11 pattern: fedora-custom-image/local-repo11/).
Once COPR builds again, submit this spec + tarball as
access-os-branding 1.1-1 to boo15mario/access-os.
