# linda — COPR packaging for Access OS

Packaging record for the `linda` RPM (with the `linda-keyd`
subpackage) in the COPR project
[boo15mario/access-os](https://copr.fedorainfracloud.org/coprs/boo15mario/access-os/),
built for `fedora-45-x86_64`.

- Package: **linda 2026.3.1-0.1.git20261223022650.b2a1749c.fc45** (x86_64)
- Upstream: https://github.com/getlinda/linda — LNVDA ("Linux
  Non-visual Desktop Access"), an NVDA-based screen reader for
  Linux. Packaged from the fork Boo15mario/LNVDA at commit
  b2a1749ce8. GPL-2.0-or-later.
- Design: the Fedora port of upstream's own `packaging/obs/`
  recipe (Meson build against Fedora system libraries; no Nix
  closure is bundled — the flake is upstream's dev environment
  only). The interpreter is Fedora 45's system python3 (3.15),
  the interpreter Fedora's python3-louis is built for. The Rust
  vbuf engine builds offline from the vendored crates in
  Source1. The Wine bridge and the openevv driver are excluded,
  as in the OBS recipe. Companion packages: `linda-python`
  (private wxPython 4.3.2 bundle) and `mathcat-for-c`, in their
  own folders here. Distro espeak-ng is used unpatched; upstream
  calls the system library "unproven" (its Nix build carries a
  downstream patch).

## Sources

The spec (`linda.spec`, with the version, snapshot, eSpeak and
ICU pins already filled by the source-preparation step) and
`linda-keyd.sysusers` live in this folder. Two sources are
binary and are **not committed to this repo**; they sit next to
the spec in the local packaging workspace and are recorded
here:

| Source | sha256 |
|---|---|
| linda-2026.3.1.tar.gz (meson dist of Boo15mario/LNVDA @ b2a1749ce8, 71,881,709 bytes) | 2db2d37c514f20252df21e94880c6deedce305e98acee9b85e4a8090350575ad |
| vendor.tar.zst (cargo vendor of the vbuf engine crates, 11,242,485 bytes) | ae738f09a964cd5decb6dc51abf8e4d854fcecb86b9a6e2e61dfd351c66d6d81 |

Both are produced by the `packaging/obs/prepare.py` flow in the
upstream tree.

## How the COPR build is produced

The SRPM is built locally, sanity-built in a Fedora 45 mock
clean chroot (BuildRequires from the Fedora repos plus the
locally built `linda-python` and `mathcat-for-c` RPMs), and
install-tested in a pristine Fedora 45 guest (306-package dnf
transaction; the `linda-keyd` sysusers scriptlet creates its
user; `linda --help` exits 0; rpmlint: 0 errors). It is then
submitted with:

```
copr-cli build -r fedora-45-x86_64 boo15mario/access-os linda-2026.3.1-0.1.git20261223022650.b2a1749c.fc45.src.rpm
```

The `.copr/Makefile` in this folder provides the equivalent
make_srpm entry point; an SCM build from this repo alone would
still need the two tarballs placed next to the spec first.
