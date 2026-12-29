# access-os-config-wm 0.1.0-12 (COPR staging)

Pinned source: https://github.com/Boo15mario/access-os-config at
`4ad364061e162020d4d5e12c94babbbcdeb5ccc5`.

This spec follows the upstream Fedora/COPR recipe, including its
administrator-preserving placement scriptlets. It adds the missing per-file
install, placement, erase and payload entries for:

- `usr/libexec/access-os-waytray-supervise` (wm-hyprland)
- migration `2026122901-ocean-gsettings-repair.sh` (wm and wm-hyprland)
- migration `2026122902-fix-autostart-login-sound.sh` (wm-hyprland)
- migration `2026122903-fix-waytray-relaunch.sh` (wm-hyprland)

The pinned source includes both updated autostart.lua copies. Migration
2026122903 exists only in wm-hyprland; do not invent a second copy.

Create the source archive from an authorized local upstream checkout:

```sh
git -C /path/to/access-os-config archive --format=tar.gz \
  --prefix=access-os-config-wm-0.1.0/ \
  4ad364061e162020d4d5e12c94babbbcdeb5ccc5 \
  -o /path/to/access-copr/access-os-config-wm/access-os-config-wm-0.1.0.tar.gz
cd /path/to/access-copr/access-os-config-wm
make -f .copr/Makefile srpm outdir=/path/to/srpm-output
```

Source archives and generated RPMs are not committed. The Makefile expects
this archive beside the spec, matching other access-copr package recipes.

**Staging only:** no COPR submission is performed here. Kate submits the
build through her own route. No COPR credentials are required for staging.
