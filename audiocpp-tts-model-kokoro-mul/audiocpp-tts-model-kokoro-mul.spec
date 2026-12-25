Name:           audiocpp-tts-model-kokoro-mul
Version:        0.20261125.f3ff357
Release:        1%{?dist}
Summary:        Kokoro-82M multilingual GGUF model for the sd_audiocpp speech module

# Kokoro-82M is Apache-2.0 (hexgrad/Kokoro-82M, LICENSE in the model
# repository; the text ships with this package).
License:        Apache-2.0
URL:            https://huggingface.co/hexgrad/Kokoro-82M
BuildArch:      noarch

# kokoro-82m-q8_0.gguf is the output of upstream's conversion
# (packaging/audiocpp-models/kokoro-mul/convert.sh: hexgrad/Kokoro-82M
# v1.0 at revision f3ff3571791e39611d31c381e3a41a3af07b4987, converted
# to GGUF q8_0 with audio.cpp's prepare_kokoro_gguf.py), exactly the
# file upstream's own audiocpp-tts-model-kokoro-mul package ships;
# its sha256 is pinned in upstream's make-source.sh and verified:
#   ddc60cafcc71257e942aa657b73384246946fc2ef77fcf3c4ba8f6da5b27ac42
Source0:        kokoro-82m-q8_0.gguf
# The model manifest (voice list), as upstream's package installs it.
Source1:        audiocpp.ini
Source2:        LICENSE

# The voice is useless without the module, but stays a separate,
# optional download: recommend, never require.
Recommends:     linux-tts

%description
The Kokoro-82M v1.0 model (hexgrad) in GGUF q8_0 form for the
sd_audiocpp Speech Dispatcher module of the linux-tts package: 41
voices in American and British English, Spanish, French, Hindi,
Italian and Brazilian Portuguese (the languages the module's Kokoro
front end covers). sd_audiocpp finds it as
/usr/share/audiocpp-tts/kokoro-mul and makes the phonemes itself.

The model is data, ~165 MB; installing it changes no configuration
and no default — the module speaks with it only when the user
chooses the audiocpp synthesizer and a Kokoro voice.

%prep
# Nothing to unpack: the sources are the payload.
cp %{SOURCE2} LICENSE

%build
# Nothing to build: the GGUF is upstream's converted model file.

%install
install -D -m 644 %{SOURCE0} %{buildroot}%{_datadir}/audiocpp-tts/kokoro-mul/kokoro-82m-q8_0.gguf
install -D -m 644 %{SOURCE1} %{buildroot}%{_datadir}/audiocpp-tts/kokoro-mul/audiocpp.ini

%files
%license LICENSE
%{_datadir}/audiocpp-tts/kokoro-mul/

%changelog
* Thu Dec 24 2026 Boo15mario <boo15mario@users.noreply.github.com> - 0.20261125.f3ff357-1
- Initial Fedora packaging: upstream's Kokoro-82M GGUF model package
  for sd_audiocpp, checksum-verified against upstream's pin.
