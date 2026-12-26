# COPR make_srpm entry point for the xdg-desktop-portal-hyprland package.
#
# Builds the SRPM from the spec in this directory. The upstream tarball
# source listed in the spec must sit next to the spec (it is NOT
# committed to git -- see README.md in this folder for the file name
# and sha256 sum). In practice this package is submitted to COPR as a
# locally built SRPM via copr-cli, like the other Access OS packages;
# this Makefile exists so the folder is self-describing and an SCM
# build works whenever the tarball is present alongside the spec.
srpm:
	rpmbuild -bs --define "_sourcedir $(CURDIR)" --define "_srcrpmdir $(outdir)" xdg-desktop-portal-hyprland.spec
