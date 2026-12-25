# audiocpp-tts-model-kokoro-mul

The Kokoro-82M v1.0 model (hexgrad/Kokoro-82M, Apache-2.0) in GGUF
q8_0 form for the sd_audiocpp module of the linux-tts package: 41
voices (American and British English, Spanish, French, Hindi,
Italian, Brazilian Portuguese). Data only, noarch; installs to
/usr/share/audiocpp-tts/kokoro-mul. Installing it changes no
configuration and no default.

The GGUF is exactly the file upstream's own
audiocpp-tts-model-kokoro-mul package ships, produced by upstream's
conversion (packaging/audiocpp-models/kokoro-mul/convert.sh:
hexgrad/Kokoro-82M v1.0 at revision
f3ff3571791e39611d31c381e3a41a3af07b4987, converted with audio.cpp's
prepare_kokoro_gguf.py). LICENSE is the Apache-2.0 text of the
model repository.

## Sources (not in git — fetch per the spec)

- kokoro-82m-q8_0.gguf
  - size: 172488032 bytes
  - sha256: ddc60cafcc71257e942aa657b73384246946fc2ef77fcf3c4ba8f6da5b27ac42
  - (the same sha256 upstream pins in
    packaging/audiocpp-models/kokoro-mul/make-source.sh)
- audiocpp.ini — the model manifest (voice list), as upstream's
  package installs it
  - sha256: b0196fa491f50f17d79417416fc6ca0baf35536ea993e8bc676bc882034c729c
