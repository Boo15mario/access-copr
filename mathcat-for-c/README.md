# mathcat-for-c — COPR packaging for Access OS

Packaging record for the `mathcat-for-c` RPM in the COPR project
[boo15mario/access-os](https://copr.fedorainfracloud.org/coprs/boo15mario/access-os/),
built for `fedora-45-x86_64`.

- Package: **mathcat-for-c 0.7.2-1.fc45** (x86_64)
- Upstream: https://github.com/daisy/MathCATForC at pinned
  revision d6b7ecce8e83ea11775fb1cc3c92b386de1957cb — the C
  interface and rules of MathCAT (mathematical speech, braille
  and navigation), a hard dependency of the `linda` screen
  reader. MIT licensed. There is no Fedora package, so it is
  packaged here as a sibling of `linda`, as in upstream's OBS
  recipe.

## Sources

The spec (`mathcat-for-c.spec`), `Cargo.lock`, `install.sh` and
`catch-panics.patch` (all from the upstream tree's
`packaging/mathcat/`) live in this folder. Source0 is a GitHub
codeload URL in the spec. Two sources are binary and are **not
committed to this repo**; they sit next to the spec in the
local packaging workspace and are recorded here:

| Source | sha256 |
|---|---|
| MathCATForC-0.7.2.tar.gz (codeload archive of the pinned revision, 20,554 bytes) | 2849c4a21312ac8e84401a33334a2ae077557d19f48e54b764cc32eed2689be9 |
| vendor.tar.zst (cargo vendor for the offline build, 25,336,831 bytes) | 0ede0c79ace6c6c727281da749c2d619e3bbefda67848600ed0f4a3256ed89e0 |

## How the COPR build is produced

The SRPM is built locally (the build runs MathCAT's cargo test
suite) and sanity-installed in a Fedora 45 guest, then
submitted with:

```
copr-cli build -r fedora-45-x86_64 boo15mario/access-os mathcat-for-c-0.7.2-1.fc45.src.rpm
```

The `.copr/Makefile` in this folder provides the equivalent
make_srpm entry point; an SCM build from this repo alone would
still need the tarballs placed next to the spec first.
