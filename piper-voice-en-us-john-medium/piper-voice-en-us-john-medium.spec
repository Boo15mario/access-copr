Name:           piper-voice-en-us-john-medium
Version:        1.0
Release:        1%{?dist}
Summary:        en_US John (medium) voice model for the Piper TTS engine

# Licensing, stated exactly as upstream states it:
# The MODEL_CARD shipped with this voice states its training data is
# LibriVox recordings with "License: public domain". The voice was
# fine-tuned from the Kristin voice, itself LibriVox / public domain.
License:        LicenseRef-PublicDomain
URL:            https://huggingface.co/rhasspy/piper-voices
Source0:        en_US-john-medium.onnx
Source1:        en_US-john-medium.onnx.json
Source2:        MODEL_CARD-john-medium

BuildArch:      noarch
# The engine that consumes these files. On Fedora the engine
# is Fedora's own "python3-piper-tts" package; openSUSE Tumbleweed
# ships it as piper-tts instead (Access OS's own OBS package).
Requires:       python3-piper-tts

# The .onnx model is a large data blob; there is nothing to debug.
%global debug_package %{nil}

%description
The en_US John (medium quality, 22,050 Hz, 1
speaker(s)) neural voice model for Piper, a fast and local neural
text-to-speech engine.

The model pair is installed to /usr/share/piper/voices/:
  en_US-john-medium.onnx       (63,531,379 bytes)
  en_US-john-medium.onnx.json  (phoneme map / inference config; piper
                              finds it automatically next to the .onnx)

Use it with, for example:
  piper --model /usr/share/piper/voices/en_US-john-medium.onnx \
        -f out.wav -- 'Hello, world.'

This package is built for Access OS, a Fedora Remix. It is not
provided or supported by the Fedora Project.

%prep
# Sources are raw data files; nothing to unpack.

%build
# Nothing to build.

%install
install -d %{buildroot}%{_datadir}/piper/voices
install -p -m 0644 %{SOURCE0} %{buildroot}%{_datadir}/piper/voices/en_US-john-medium.onnx
install -p -m 0644 %{SOURCE1} %{buildroot}%{_datadir}/piper/voices/en_US-john-medium.onnx.json
install -d %{buildroot}%{_docdir}/%{name}
install -p -m 0644 %{SOURCE2} %{buildroot}%{_docdir}/%{name}/MODEL_CARD

%files
%dir %{_datadir}/piper
%dir %{_datadir}/piper/voices
%{_datadir}/piper/voices/en_US-john-medium.onnx
%{_datadir}/piper/voices/en_US-john-medium.onnx.json
%dir %{_docdir}/%{name}
%doc %{_docdir}/%{name}/MODEL_CARD

%changelog
* Mon Dec 28 2026 Alek Don Balaberda <alek@boo15mario.com> - 1.0-1
- Initial package of the en_US-john-medium Piper voice for Access OS.
  Model files taken verbatim from rhasspy/piper-voices
  (en/en_US/john/medium). sha256(onnx):
  789c6c875726e627ddee93d51d8727859abe9c091c3d141591f4b83c2072e988
