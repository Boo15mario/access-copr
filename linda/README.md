# linda — Fedora packaging for Access OS

Recipe for the `linda` screen reader and `linda-keyd` keyboard service,
targeting `fedora-45-x86_64`. Upstream: https://github.com/getlinda/linda,
GPL-2.0-or-later.

- Snapshot: **2026.3.1+git20261229062010.ca81ee54b4-1.fc45**.
- Commit: `ca81ee54b4737e2980b9e3a72fbac009a71bd1a2`,
  2026-12-29 06:20:10 UTC. This is upstream main, not a tagged release.
- Version uses the same `base+git<UTC timestamp>.<10-character hash>`
  scheme as OBS; the former Fedora git snapshot Release moves into
  Version, with Fedora Release starting at `1%{?dist}`.
- Meson builds the rewritten C++ native engine and keyboard service
  against Fedora system libraries, with no Nix closure, Rust toolchain,
  cargo vendor archive, or network source download during the build.
- Interpreter: Fedora 45 system Python 3.15, matching python3-louis.
  Unchanged companions: `linda-python >= 4.3.2` (private wxPython bundle)
  and `mathcat-for-c = 0.7.2`. Their recipes are not part of this update.
- The optional Wine bridge and openevv driver remain excluded as in OBS.
  GDM, Plasma Login Manager user units/drop-in, and LightDM configuration
  templates are included. LightDM templates are not enabled automatically.
- Distro eSpeak NG 1.52.0 is used unpatched; upstream calls the system
  library unproven. ICU ABI remains 78. Verified target pkg-config values
  are eSpeak 1.52.0 and ICU 78.3.

## Sources

`linda.spec` and the unchanged `linda-keyd.sysusers` are tracked here.
The binary source archive is not committed:

| Source | Bytes | SHA256 |
|---|---:|---|
| linda-2026.3.1.tar.gz | 72500682 | 278cec18fa1b85af76138f38ef337aa4f9c2072186487565d790364ac8043992 |

The source is `git archive --prefix=linda-2026.3.1/` of the exact commit
above, with `user_docs-built` added from upstream `tools/build-artifacts
--doc-languages all` after it completed (93 documents). It is compressed
with `gzip -n`. There is no vendor.tar.zst: upstream removed Rust from
these native components. `linda-keyd.sysusers` matches the upstream file.

## Build and submission

Place the archive next to the spec, then run the `.copr/Makefile` SRPM
entry point, or:

```
rpmbuild -bs --define "_sourcedir $PWD" --define "_srcrpmdir $PWD" linda.spec
mock -r fedora-45-x86_64 --addrepo file:///home/builder/linda-deps \
  --rebuild linda-2026.3.1+git20261229062010.ca81ee54b4-1.fc45.src.rpm \
  --resultdir /home/builder/linda-snapshot/mock-ca81ee54b4-1
```

The local dependency repository contains the existing Fedora 45
`linda-python-4.3.2-1` and `mathcat-for-c-0.7.2-1` binary RPMs.
SRPM publication/COPR submission is a separate coordinator action;
this recipe update does not submit a COPR build.
## Verification of this snapshot

The exact staged SRPM passed a clean Fedora 45 mock rebuild (exit 0,
17 minutes 24 seconds). Both selected Meson suites passed: application
resources and staged installation, 2 OK / 0 failures. The staged isolated
Python launcher `--help` and the MathCAT, CLDR, Afrikaans locale and
English user-guide checks passed. RPM payload queries confirmed the
launcher, keyd helper, Plasma units and LightDM templates. This is build
and payload verification, not a fresh desktop/session integration test.
