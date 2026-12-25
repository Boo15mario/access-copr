# COPR make_srpm entry point for the audiocpp-tts-model-kokoro-mul package.
#
# Builds the SRPM from the spec in this directory. The source tarballs
# listed in the spec must sit next to the spec (they are
# NOT committed to git -- see README.md in this folder for the file
# names and sha256 sums). In practice this package is submitted to COPR as
# a locally built SRPM via copr-cli, like the other Access OS
# packages; this Makefile exists so the folder is self-describing and
# an SCM build works whenever the tarballs are present alongside the
# spec.

srpm:
	rpmbuild -bs --define "_sourcedir $(CURDIR)" --define "_srcrpmdir $(outdir)" audiocpp-tts-model-kokoro-mul.spec
