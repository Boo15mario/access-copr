# muse-cli — COPR packaging for Access OS

Packaging record for the `muse-cli` RPM in the COPR project
[boo15mario/access-os](https://copr.fedorainfracloud.org/coprs/boo15mario/access-os/),
built for `fedora-45-x86_64`.

- Package: **muse-cli 0.3.33-1.fc45** (x86_64)
- Upstream: https://github.com/nikships/muse-cli (PyPI: `muse-cli`),
  a community-built command-line client for a personal muse.ai agent.
  MIT licensed. The optional voice-call extra is not packaged.
- Design: bundled private-directory RPM. The upstream wheels for
  muse-cli and its full Python dependency closure are SRPM sources,
  installed offline at build time into `/usr/lib/muse-cli`;
  `/usr/bin/muse-cli` is a small shell launcher that runs
  `python3 -m muse_cli` with that directory on PYTHONPATH.
  `Requires: python(abi) = 3.15` (Fedora 45's system Python).

## Sources

The spec (`muse-cli.spec`) and the launcher (`muse-cli.sh`) live in
this folder. The wheel sources are binary blobs (~19 MB total) and are
**not committed to this repo**; they are vendored locally with the
packaging workspace and recorded in the spec header with their PyPI
sha256 sums:

| Wheel | sha256 |
|---|---|
| muse_cli-0.3.33-py3-none-any.whl | 15496dfad190a4f799f221f0a0a42f674c8f83de34d40e9576e58290f83cc50f |
| curl_cffi-0.17.1-cp310-abi3-manylinux2014_x86_64.manylinux_2_17_x86_64.whl | 1772943383feef3e9d3234c0f7955a7a03de8ccf4b9d765a61d03fa3918bd232 |
| noiseprotocol-0.3.1-py3-none-any.whl | 2e1a603a38439636cf0ffd8b3e8b12cee27d368a28b41be7dbe568b2abb23111 |
| protobuf-7.37.0-cp310-abi3-manylinux2014_x86_64.whl | b711b8fea9ed92527a2239b1fc22b6f70a05ef1d58ff602d4698e35f10b271c7 |
| cryptography-51.0.1-cp311-abi3-manylinux2014_x86_64.manylinux_2_17_x86_64.whl | aed7bd2c5880af4e8dca50e56433c2f796a024fd6320f6eec904e228fccecae9 |
| cffi-2.1.1-cp315-cp315-manylinux2014_x86_64.manylinux_2_17_x86_64.whl | aeae0e330c9f6acd681f647d46cefd30c29f93e3392882e792e82080c9691399 |
| pycparser-3.12-py3-none-any.whl | a076f3f489b39b43ed13563a1dafe42447445bec2e294154ec5c57fcdda4c85e |
| certifi-2026.11.20-py3-none-any.whl | 7422df25243767b9877031a2248cb14d09ddac9beee846f4cef3d5c9191d488f |

Note on cffi: Fedora 45's system Python is 3.15, so the cp315 cffi
wheel is used (the abi3 wheels cover the rest of the closure on 3.15).

## How the COPR build is produced

Following the established Access OS packaging route, the SRPM is
built locally in a Fedora 45 chroot (`rpmbuild -bs` plus a local
`rpmbuild -ba` sanity build and an install test: `muse-cli --version`
prints `muse-cli 0.3.33`), then submitted with:

```
copr-cli build -r fedora-45-x86_64 boo15mario/access-os muse-cli-0.3.33-1.fc45.src.rpm
```

The `.copr/Makefile` in this folder provides the equivalent make_srpm
entry point for completeness; an SCM build from this repo alone would
still need the wheel files placed next to the spec first.
