# COPR make_srpm entry point. Supply the pinned source archive alongside the spec.
.PHONY: srpm
outdir ?= .
srpm:
	mkdir -p "$(outdir)"
	rpmbuild -bs --define "_sourcedir $(CURDIR)" --define "_srcrpmdir $(outdir)" access-os-config-wm.spec
