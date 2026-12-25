# linux-tts-espeak

Private espeak-ng master build for linux-tts, installed under
/usr/lib64/linux-tts/espeak-ng (library, tools, headers and
espeak-ng-data), apart from the distribution's espeak-ng, which it
neither replaces nor conflicts with. The linux-tts phonemizers need
the master-branch dictionary rules (the stress mark U+0301) that no
released espeak-ng has — the reason upstream ships this private copy
(packaging/linux-tts-espeak in the linux-tts repository).
GPL-3.0-or-later. Subpackage: linux-tts-espeak-devel.

## Sources (not in git — fetch per the spec)

- linux-tts-espeak-1.53.0.tar.xz — the GitHub archive of espeak-ng at
  commit fe4ad0aa63a91d1ba3b90bb634e6aead00cd8aba, repacked with the
  package name as top directory
  - size: 14367004 bytes
  - sha256: 4b01098e16fea3fb8234ed900a328eab0bc2ec2338c644cc58fd96b6b669a368
  - the archive itself (before repacking) is pinned by upstream in
    packaging/linux-tts-espeak/release.sha256:
    86a2f8a98e13f5524542fcf2a89349c2d9f055e71bd5e0290f31505bc40ac16e
