# COPR make_srpm entry point for the miracle-wm package.
#
# Downloads the upstream source tarball named by the spec (tarballs are
# NOT committed to git -- see README.md in this folder for the sha256),
# then builds the SRPM from the spec in this directory.
srpm:
	spectool -g --define "_sourcedir $(CURDIR)" miracle-wm.spec
	rpmbuild -bs --define "_sourcedir $(CURDIR)" --define "_srcrpmdir $(outdir)" miracle-wm.spec
