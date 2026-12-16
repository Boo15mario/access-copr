# blindpilot — COPR packaging for Access OS

Packaging record for the `blindpilot` RPM in the COPR project
[boo15mario/access-os](https://copr.fedorainfracloud.org/coprs/boo15mario/access-os/),
built for `fedora-45-x86_64`.

- Package: **blindpilot 0.71.0-1.fc45** (x86_64)
- COPR build: **11520096** (succeeded)
- Upstream: https://github.com/serrebidev/BlindPilot — a
  screen-reader-first desktop front end for AI coding agents
  (Claude Code, Codex, Muse Code and others), a fork of Claude
  Code Reader. MIT licensed.
- Design: bundled private-directory RPM. Upstream's official Linux
  build — a PyInstaller bundle carrying its own Python 3.12,
  wxPython/wxWidgets 3.3 and GTK 3 — is installed into
  `/usr/lib/blindpilot`; `/usr/bin/blindpilot` is a small shell
  launcher, and the package adds a desktop entry and icon.
  The bundle route is used because upstream supports Linux only as
  this frozen build: PyPI publishes no Linux wxPython wheel, and
  the app requires wxPython 4.3.2 / wxWidgets 3.3, newer than
  Fedora 45's python3-wxpython4 (4.2.5). The bundle is fully
  self-contained: the RPM needs no extra packages at install time.
  BlindPilot is only a front end — the agent CLIs it drives are
  separate and are not included.

## Sources

The spec (`blindpilot.spec`), launcher (`blindpilot.sh`), desktop
entry (`blindpilot.desktop`) and upstream `LICENSE` live in this
folder. Two sources are binary and are **not committed to this
repo**; they sit next to the spec in the local packaging workspace
and are recorded here:

| Source | sha256 |
|---|---|
| BlindPilot-Linux-x64.tar.gz (upstream v0.71.0 release asset, 171,492,814 bytes) | 85de02448f253755fd89d2eafb0753e69c973b355b2d4f071bdd6ef6cff5757d |
| BlindPilot-1024.png (icon, from the upstream repo at tag v0.71.0, `packaging/BlindPilot-1024.png`) | 53b957e41f7a14db1da05820857465e9d6af4744d722ff40555e2b1e6ecf53ff |

The tarball's sha256 matches the value upstream publishes in
`BlindPilot-Linux-x64.tar.gz.sha256` for the v0.71.0 release.

## How the COPR build is produced

Following the established Access OS packaging route, the SRPM is
built locally in a Fedora 45 chroot (`rpmbuild -bs` plus a local
`rpmbuild -ba` sanity build and an install test: the RPM installs
with no extra dependencies, `ldd` on the bundled executable reports
no missing libraries, and the app launches headless under Xvfb and
creates its first-run config), then submitted with:

```
copr-cli build -r fedora-45-x86_64 boo15mario/access-os blindpilot-0.71.0-1.fc45.src.rpm
```

The `.copr/Makefile` in this folder provides the equivalent
make_srpm entry point for completeness; an SCM build from this repo
alone would still need the tarball and icon placed next to the spec
first.
