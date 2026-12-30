# hypr-access-announcer — COPR packaging

COPR: `boo15mario/access-os`, package `hypr-access-announcer`,
fedora-45-x86_64. Spec + this README are the packaging sources of
record; the source tarball is the GitHub archive of the upstream tag
(Source0 in the spec, fetched by COPR at SRPM build time — this repo
does not carry tarballs for archive-URL packages, cf. hypridle).

## Source

Upstream: Boo15mario/hypr-access, tag `v0.1.0` =
`e571c3fb75f19dd430dd8f55cb5fb8ec343c92ba`. The GitHub archive
extracts to `hypr-access-0.1.0/` (repo name, not package name), so
the spec's %autosetup names that directory explicitly and renames
the download to `hypr-access-announcer-0.1.0.tar.gz` via the `#/`
fragment.

The v0.1.0 tag was moved once before anything published (ba60ee0 ->
e571c3f): e571c3f makes the plugin's install destination follow
CMAKE_INSTALL_LIBDIR, without which it landed in /usr/lib instead of
/usr/lib64.

## Notes

- BuildRequires `hyprland-devel` is the point of the package: the
  plugin loader verifies a header hash, so the plugin must be built
  against this COPR's Hyprland 0.57.2 headers.
- Fedora's cmake preset does not force `--no-undefined`, so the
  plugin's deliberately undefined compositor symbols link as-is
  (the OBS spec needs an override for this; this one does not).
- The build also compiles the repo's test tools (loader harness and
  header-hash probe, wired into CTest upstream); they are not
  installed and do not run in the COPR build. They run green from a
  clean clone (100% tests passed, 2/2).

## Verification

Publication is proven from the public COPR repository (repodata +
downloaded RPM payload), never from build success alone; the build
id and payload hashes are recorded here after the first published
build lands.
