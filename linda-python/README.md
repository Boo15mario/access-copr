# linda-python — COPR packaging for Access OS

Packaging record for the `linda-python` RPM in the COPR project
[boo15mario/access-os](https://copr.fedorainfracloud.org/coprs/boo15mario/access-os/),
built for `fedora-45-x86_64`.

- Package: **linda-python 4.3.2-1.fc45** (x86_64)
- Design: a private Python bundle for the `linda` screen reader,
  installed into `/usr/lib64/linda/python` and used by no other
  package. It exists because Fedora 45 cannot supply what Linda
  needs: Fedora's wxPython is 4.2 (its wxWidgets does not expose
  list rows to AT-SPI; Linda requires wxPython 4.3.2 /
  wxWidgets 3.3.4), and there is no `python3-schedule` package
  in Fedora 45 at all. The bundle carries wxPython 4.3.2,
  detect-secrets 1.5.0 and schedule 1.2.2, mirroring the
  private bundle in upstream's OBS recipe.

## Sources

The spec (`linda-python.spec`) lives in this folder; its three
sources are PyPI sdists (the spec lists their
files.pythonhosted.org URLs). The local copies used to build
the SRPM sit next to the spec in the local packaging workspace,
are **not committed to this repo**, and are recorded here:

| Source | sha256 |
|---|---|
| wxpython-4.3.2.tar.gz (65,858,455 bytes) | 5531baa9344488a15081a6b2eaeb67af047d12a814cf657c082360ccc37204fb |
| detect_secrets-1.5.0.tar.gz (97,351 bytes) | 6bb46dcc553c10df51475641bb30fd69d25645cc12339e46c824c1e0c388898a |
| schedule-1.2.2.tar.gz (26,452 bytes) | 15fe9c75fe5fd9b9627f3f19cc0ef1420508f9f9a46f45cd0769ef75ede5f0b7 |

The sha256 sums match the pins in the upstream tree's uv.lock.

## How the COPR build is produced

The SRPM is built locally (the wxPython build runs its %check
under xvfb: wx imports and the schedule module works), then
submitted with:

```
copr-cli build -r fedora-45-x86_64 boo15mario/access-os linda-python-4.3.2-1.fc45.src.rpm
```

The `.copr/Makefile` in this folder provides the equivalent
make_srpm entry point; an SCM build from this repo alone would
still need the tarballs placed next to the spec first.
