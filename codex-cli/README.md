# codex-cli — packaging for Access OS

RPM packaging of OpenAI's Codex CLI 0.179.0 for the Access OS COPR
(boo15mario/access-os), following the same bundled private-directory
pattern as muse-cli.

- Spec: `codex-cli.spec`; launcher: `codex.sh` (installed as
  /usr/bin/codex); `.copr/Makefile` is the make_srpm entry point.
- Design: the upstream npm tarballs are SRPM sources and are
  installed offline in %install into /usr/lib/codex-cli/node_modules/
  (@openai/codex Node launcher + @openai/codex-linux-x64 native
  binary package), so COPR's network-less builders need nothing
  from the net. The node_modules layout is required: upstream's
  bin/codex.js resolves the platform package with Node module
  resolution. Requires: nodejs (Fedora 45 provides it via nodejs22).
- Vendored sources (NOT committed to git; recorded here):
  - codex-0.179.0.tgz — 4,956 bytes —
    sha256 5d4c949982396e7cdab06646913bd7b45349021d533658bc35adb5c0ab638363
  - codex-0.179.0-linux-x64.tgz — 161,972,582 bytes —
    sha256 d30846a4ec4cf6176887936b204af7cf2125c06869958194856a4cc5d08e4810
  Both verified against the npm registry's published sha512
  integrity values.
- Build route: build the SRPM locally (Fedora 45 chroot), then
  `copr-cli build -r fedora-45-x86_64 boo15mario/access-os <srpm>`.
