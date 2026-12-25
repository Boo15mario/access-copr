# libzyphra-textnorm-tts

Private zyphra-textnorm C library for linux-tts, installed as
/usr/lib64/linux-tts/libzyphra_textnorm.so.0 and dlopen'ed by the
sd_audiocpp module at run time for the languages other than Russian.
Zyphra/zyphra-textnorm at commit
8a73d05042fee39808a1899522281e0f3d51387e (release 0.3.2), the same
source as upstream's packaging/zyphra-textnorm in the linux-tts
repository. Licence: MIT AND Apache-2.0 AND Unicode-3.0 (upstream's
own Cargo.toml declaration; the vendored crates keep their own
MIT/Apache-2.0 licences).

## Sources (not in git — fetch per the spec)

- libzyphra-textnorm-tts-0.3.2.tar.xz — git archive of the commit above
  - size: 15922416 bytes
  - sha256: d14d1f88f2b0effef3617f064436d1c3f0d5e5e02e9b48ec87f85a052fbbb9ba
- zyphra-textnorm-vendor-0.3.2.tar.xz — the crates of Cargo.lock,
  vendored with `cargo vendor --locked` (checksums as in Cargo.lock),
  so the build needs no network
  - size: 3654776 bytes
  - sha256: 23fba4bcaa50ad36ad18fd45cca3cb31be1bd0dbf89501ddc2bbd81dd2b09606
