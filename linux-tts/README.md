# linux-tts

Speech Dispatcher module sd_audiocpp for the audio.cpp voices
(Kokoro, Piper GGUF, Supertonic, Pocket TTS, Kitten TTS), from
upstream linux-tts v0.1.2 (github.com/gtubolcev/linux-tts),
GPL-3.0-or-later. Only the audiocpp engine is built; the sherpa-onnx,
Vosk, ONNX-Kokoro, TeraTTS and Silero modules are disabled (the
sherpa path needs upstream's private ONNX Runtime build, which is
not part of the v0.1.2 release binaries). Subpackages:
linux-tts-kokoro-data (Kokoro phoneme data) and linux-tts-text
(private text-pipeline library).

Fedora patch: linux-tts-module-dir.patch — meson hardcodes the
module directory as prefix/lib; Fedora's speech-dispatcher reads
%{_libdir}/speech-dispatcher-modules, so the patch uses libdir.

## Sources (not in git — fetch per the spec)

- linux-tts-0.1.2.tar.xz — git archive of the v0.1.2 tag
  - size: 7273000 bytes
  - sha256: b8ab67402902f2bd8c9a76a357740937b60150e625ae6ad197bfe05d7a98343e

Build order: linux-tts-espeak and libaudiocpp-tts first (their
-devel packages provide the private pkg-config files), then
libzyphra-textnorm-tts (dlopen'ed at run time), then this package.
The Kokoro voice itself is the separate audiocpp-tts-model-kokoro-mul
package (Apache-2.0 data).
