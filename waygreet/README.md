# waygreet — COPR packaging for Access OS

Packaging record for the `waygreet` RPM in the COPR project
[boo15mario/access-os](https://copr.fedorainfracloud.org/coprs/boo15mario/access-os/),
built for `fedora-45-x86_64`.

- Package: **waygreet 0.1.0-3.fc45** (x86_64)
- Upstream: https://github.com/Boo15mario/waygreet — an
  accessibility-first Wayland GTK4 greeter for greetd, written in
  Rust with Relm4. It runs inside cage, starts the Orca screen
  reader and PipeWire audio by default, and ships the
  `waygreet-orca` systemd user unit. MIT licensed. The spec also
  lives in the upstream repo; this folder is the packaging record
  for the COPR build.

## Sources

Only the spec (`waygreet.spec`) lives in this folder. The two
source tarballs are binary and are **not committed to this repo**;
they sit next to the spec in the local packaging workspace
(`~/workspace/wm-packaging/`) and are recorded here:

| Source | sha256 |
|---|---|
| waygreet-0.1.0.tar.gz (upstream source tree, 56,391 bytes) | 8b17389a2bb24ffe80e26d64e31003854dd5dd2e2bbba8d307f45899cfab2278 |
| waygreet-0.1.0-vendor.tar.xz (cargo vendor closure for the offline COPR build, 30,924,268 bytes) | 365314f5979683162dc952359f75858ab1e37be3c52e0818a1adf9f67c84e5b2 |

## How the COPR build is produced

The SRPM is built locally, verified with a full mock rebuild in a
Fedora 45 guest (clean chroot, only the spec's BuildRequires
installed — the environment that exposed the 0.1.0-2 failure), then
submitted with:

```
copr-cli build -r fedora-45-x86_64 boo15mario/access-os waygreet-0.1.0-3.fc45.src.rpm
```

## Release notes

- 0.1.0-3 (2026-12-25): add `BuildRequires: systemd-rpm-macros`.
  `%{_userunitdir}` is defined by that package's rpm macros; in
  COPR's minimal buildroot it was undefined, so the `%files` entry
  for `waygreet-orca.service` did not expand to an absolute path
  and rpmbuild failed in `%files` (build 11594874). No other
  change. COPR build: see the resubmit state file
  (`copr-f45-resubmit-state.md`) for the landed build id.
- 0.1.0-2 (2026-12-18): security fixes from the Hermes review
  (credential redaction, greetd conversation state machine, no
  DemoAuthenticator fallback, UID-scoped accessibility checks).
- 0.1.0-1 (2026-12-18): initial package.
