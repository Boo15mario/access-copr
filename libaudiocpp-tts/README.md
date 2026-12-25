# libaudiocpp-tts

Private audio.cpp C library (ggml speech models) for linux-tts,
installed under /usr/lib64/linux-tts/audiocpp. audio.cpp at commit
7c0253d24a754f77484c2930a1b84e2e1435d3e8 (0.9.8+git20261217.7c0253d),
the same source as upstream's audiocpp-tts Debian packaging in the
linux-tts repository (packaging/audiocpp-tts). Licences:
Apache-2.0 AND MIT AND BSD-2-Clause AND BSD-3-Clause (per-file
mapping in upstream's debian/copyright).

The nine patches are upstream's own packaging patches
(packaging/audiocpp-tts/debian/patches, series order).
audiocpp.pc.in is upstream's pkg-config template (audio.cpp ships
none); the spec substitutes @LIBDIR@/@VERSION@ at install time.

## Sources (not in git — fetch per the spec)

- libaudiocpp-tts-0.9.8.tar.xz — git archive of the commit above with
  the Files-Excluded paths of upstream's debian/copyright removed
  (model weights, test/demo audio of unclear licences, the web UI,
  documentation, unused model families)
  - size: 11274288 bytes
  - sha256: bb3c3566694bf518e5afc694f11ecda30477a9590ff9f005484d452311b36501

Build note: only the `audiocpp` CMake target is built, with at most
2 parallel jobs — the Vulkan shader translation units run out of
memory above that on small builders (upstream's packaging notes the
same).
