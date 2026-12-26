# linux-tts

Speech Dispatcher module sd_audiocpp for the audio.cpp voices
(Kokoro, Piper GGUF, Supertonic, Pocket TTS, Kitten TTS), from
upstream linux-tts v0.1.3 (github.com/gtubolcev/linux-tts),
GPL-3.0-or-later. Only the audiocpp engine is built. Upstream removed
the standalone sherpa-onnx, Vosk, ONNX-Kokoro, TeraTTS and Silero
modules in v0.1.3; none were packaged here before. Kokoro and TeraTTS
frontends within sd_audiocpp remain enabled automatically by the
espeak-ng and json-glib build dependencies. Subpackages:
linux-tts-kokoro-data (Kokoro phoneme data) and linux-tts-text
(private text-pipeline library).

Fedora patch: linux-tts-module-dir.patch — meson hardcodes the
module directory as prefix/lib; Fedora's speech-dispatcher reads
%{_libdir}/speech-dispatcher-modules, so the patch uses libdir.

## Sources (not in git — fetch per the spec)

- linux-tts-0.1.3.tar.xz — git archive of the v0.1.3 tag
  - commit: 267ade1133de2a93dd077cbbd34d38a5fc196a65
  - size: 7310672 bytes
  - sha256: d60c5654de2e797a8f81b9adfa071b32a186d64e0389bf4c5abd35d4fab7d763

Generate from an upstream git checkout (there is no linux-tts
make-source.sh in this recipe):

```sh
git archive --format=tar --prefix=linux-tts-0.1.3/ v0.1.3 | xz -T1 > linux-tts-0.1.3.tar.xz
```

Build order: linux-tts-espeak and libaudiocpp-tts first (their
-devel packages provide the private pkg-config files), then
libzyphra-textnorm-tts (dlopen'ed at run time), then this package.
The Kokoro voice itself is the separate audiocpp-tts-model-kokoro-mul
package (Apache-2.0 data).
