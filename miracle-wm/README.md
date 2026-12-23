# miracle-wm

Packaging for [miracle-wm](https://github.com/miracle-wm-org/miracle-wm), the
tiling Wayland compositor the Access OS WM edition is built on.

This folder stages the bump from Fedora 45's miracle-wm 0.11.0 to upstream
**0.13.0** (released 2026-12-21). It is based on Fedora's own f45 spec with
three changes:

- Version bumped to 0.13.0.
- The 0.11.0 backport patch is dropped — the fix is in the upstream release.
- URL points at the renamed upstream org (`miracle-wm-org`).

The source tarball is NOT committed (per this repo's pattern). Fetch it with:

    spectool -g miracle-wm.spec

`miracle-wm-0.13.0.tar.gz` sha256:
`911cf1bc36436762e8312300921429248d02b6ce4bbd442558b1e0c4c2fb8797`

Status: **staged for review — not submitted to COPR, not published.**
