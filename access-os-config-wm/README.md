# access-os-config-wm 0.1.0-13 (COPR staging)

Pinned source: https://github.com/Boo15mario/access-os-config at
`9e36e2719112f3400c470c497c0fee7b7729d758`.

This spec follows the upstream Fedora/COPR recipe, including its
administrator-preserving placement scriptlets. It adds the missing per-file
install, placement, erase and payload entries for:

- `usr/libexec/access-os-waytray-supervise` (wm-hyprland)
- `usr/libexec/access-os-hypr-access-load` (wm-hyprland)
- migration `2026123001-hypr-access-autostart.sh` (wm-hyprland)
- migration `2026122901-ocean-gsettings-repair.sh` (wm and wm-hyprland)
- migration `2026122902-fix-autostart-login-sound.sh` (wm-hyprland)
- migration `2026122903-fix-waytray-relaunch.sh` (wm-hyprland)

The pinned source includes both updated autostart.lua copies. Migrations
2026122903 and 2026123001 exist only in wm-hyprland; do not invent a second copy.

Create the source archive from an authorized local upstream checkout:

```sh
git -C /path/to/access-os-config archive --format=tar.gz \
  --prefix=access-os-config-wm-0.1.0/ \
  9e36e2719112f3400c470c497c0fee7b7729d758 \
  -o /path/to/access-copr/access-os-config-wm/access-os-config-wm-0.1.0.tar.gz
cd /path/to/access-copr/access-os-config-wm
make -f .copr/Makefile srpm outdir=/path/to/srpm-output
```

Source archives and generated RPMs are not committed. The Makefile expects
this archive beside the spec, matching other access-copr package recipes.

**Staging only:** no COPR submission is performed here. Kate submits the
build through her own route. No COPR credentials are required for staging.

Release13 spec is byte-identical to the pinned upstream spec (which now includes the complete inherited enumeration), including `%check` for tests/test-release13.py from Source0. Requires python3 and hypr-access-announcer. `STAGING-VERIFICATION.json` records the exact reproducible archive SHA256, all 53 installed per-file entries, executable modes/bytes, placement/erase coverage and isolated test/shell-syntax results. RPM tooling is absent here: no actual SRPM/RPM build or RPM macro-parser validation is claimed. Expanded `%install` was executed in an isolated BUILDROOT; system-changing scriptlets were syntax-checked, not executed on the host.
