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

Published: COPR build **11612116** (fedora-45-x86_64 only) succeeded
2026-12-29. The first submission (build 11612111, all chroots)
failed on fedora-43/44: those chroots have no hyprland-devel — this
project's Hyprland stack is built for fedora-45 only — so the
package is submitted for the fedora-45-x86_64 chroot, which is also
the only one the Fedora WM image consumes.

Publication proven from the public repository, not from build
success: the fedora-45-x86_64 repodata lists
`hypr-access-announcer-0.1.0-1.fc45.x86_64.rpm` with sha256
`fcbe424e1dcf4846ed3032032139462b607b7b2dd9645d206e1b097e5e7c86bf`;
the downloaded RPM's sha256 matches it exactly. Payload:
`/usr/lib64/hypr-access/hypr-access-announcer.so` (57,824 bytes,
sha256 `6faadc0e53acc49b86d4857fc13e495b84163cb75de46ebdb7bc39e2572d409a`,
exporting pluginAPIVersion, pluginInit, pluginExit), plus README.md
as %doc and the LICENSE. The SRPM was built locally from this spec +
the GitHub archive (sha256
`fe58934466860bb5343809ba7148df7e623ae34e0f8d31c279fb04263bd2cbb4`)
because Sarah's route has no COPR credentials; submission went
through Kate's copr-cli.
