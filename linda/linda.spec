# Fedora port of upstream's packaging/obs/linda.spec.in (getlinda/linda).
# 2026.3.1 and 20261229062010.ca81ee54b4 are filled by the source-preparation step, the
# same way packaging/obs/prepare.py fills the OBS template: VERSION is the
# Meson project version (2026.3.1 for the current fork HEAD) and SNAPSHOT is
# the UTC commit time + short hash of getlinda/linda main.
# 1.52.0 and 78 are filled at the same time from the
# target release's pkg-config data (Fedora 45: espeak-ng 1.52.0, icu-uc
# 78.3). The OBS template expands %%(pkg-config ...) while parsing, which
# only works where the -devel packages are already installed; a clean
# Fedora buildroot parses the spec before they are, so the values are
# pinned literally here instead. Linda records eSpeak's version and the
# ICU ABI at build time, so the strict pins are upstream's intent; a
# distro update to either library needs the pins refreshed and a rebuild.
#
# Fedora differences from the OBS recipe:
#   * The interpreter is Fedora 45's system python3 (3.15), the interpreter
#     Fedora's python3-louis is built for -- the same rule the OBS recipe
#     applies on Tumbleweed with python3.13. Meson requires >= 3.13.
#     Upstream tests Linda itself on 3.14/3.15 as well as 3.13; the 3.15
#     caveat in upstream's AGENTS.md (no PyQt6) touches only a test
#     fixture, not the runtime.
#   * espeak-ng data is unversioned on Fedora: /usr/share/espeak-ng-data.
#   * SUSE's %%service_add_* / %%sysusers_generate_pre / %%fdupes macros are
#     replaced by Fedora's %%systemd_* scriptlets, %%sysusers_create_package
#     and a plain note (no %%fdupes macro exists on Fedora; the dedupe is
#     cosmetic and is not replicated).
%define upstream_version 2026.3.1
%define snapshot 20261229062010.ca81ee54b4
%define espeak_version 1.52.0
%define icu_major 78
%define private_dir %{_libdir}/linda/python
%global __provides_exclude_from ^%{_libdir}/linda/.*

Name:           linda
Version:        %{upstream_version}+git%{snapshot}
Release:        1%{?dist}
Summary:        Linux screen reader based on NVDA
License:        GPL-2.0-or-later
URL:            https://github.com/getlinda/linda
Source0:        linda-%{upstream_version}.tar.gz
# Byte-identical copy of linux/keyd/linda-keyd.sysusers from the source
# tree, kept as a Source so %%sysusers_create_package can embed it in the
# %%pre scriptlet the documented Fedora way (the macro cats the file at
# build time; a path relative to the source tree does not resolve there).
Source2:        linda-keyd.sysusers
BuildRequires:  cldr-emoji-annotation
BuildRequires:  gcc-c++
BuildRequires:  gettext
BuildRequires:  liblouis-devel
BuildRequires:  linda-python >= 4.3.2
BuildRequires:  mathcat-for-c = 0.7.2
BuildRequires:  meson >= 1.4
BuildRequires:  ninja-build
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(libevdev)
BuildRequires:  pkgconfig(gio-unix-2.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(nlohmann_json)
BuildRequires:  pkgconfig(atspi-2)
BuildRequires:  pkgconfig(espeak-ng)
BuildRequires:  pkgconfig(icu-uc)
BuildRequires:  pkgconfig(liblouis)
BuildRequires:  pkgconfig(libpipewire-0.3) >= 0.3.50
BuildRequires:  python3-devel
BuildRequires:  python3-louis
BuildRequires:  python3-markdown
BuildRequires:  python3-pyphen
BuildRequires:  python3-configobj
BuildRequires:  python3-cryptography
BuildRequires:  python3-gobject
BuildRequires:  python3-nh3
BuildRequires:  python3-pyserial
BuildRequires:  python3-xlib
BuildRequires:  python3-regex
BuildRequires:  python3-requests
# No python3-schedule in Fedora 45 (dnf repoquery, Dec 23 2026); the
# module ships in linda-python's private bundle instead.
BuildRequires:  python3-url-normalize
BuildRequires:  python3-xkbcommon
BuildRequires:  systemd-rpm-macros
# Runtime typelibs, also wanted present for the build's checks.
BuildRequires:  at-spi2-core
BuildRequires:  gtk3
Requires:       at-spi2-core
# Loaded by ctypes. Linda records the ICU ABI and eSpeak's versioned data path.
Requires:       espeak-ng = %{espeak_version}
Requires:       libicuuc.so.%{icu_major}()(64bit)
Requires:       linda-python >= 4.3.2
Requires:       mathcat-for-c = 0.7.2
Requires:       python3-louis
Requires:       python3
Requires:       python3-markdown
Requires:       python3-pyphen
Requires:       python3-configobj
Requires:       python3-cryptography
Requires:       python3-gobject
Requires:       python3-nh3
Requires:       python3-pyserial
Requires:       python3dist(python-xlib)
Requires:       python3-regex
Requires:       python3-requests
# schedule comes from the linda-python private bundle (no F45 package).
Requires:       python3-url-normalize
Requires:       python3-xkbcommon
Requires:       gtk3
Recommends:     pulseaudio-libs
Recommends:     linda-keyd
Recommends:     python3-brlapi
Recommends:     python3-pywayland

%description
Linda reads the Linux desktop with speech and braille. It uses AT-SPI,
PipeWire and the Python interpreter shipped by the distribution. This
package is built from an upstream getlinda/linda snapshot for Access OS.

%package keyd
Summary:        Keyboard capture service for Linda on Wayland
Requires:       dbus
Requires:       polkit
%{?sysusers_requires}
%{?systemd_requires}

%description keyd
System service providing keyboard access to the screen reader in the
active session. It is needed on Wayland and optional on X11.

%prep
%setup -q -n linda-%{upstream_version}

%build
export CXXFLAGS="%{optflags}"
meson setup build --prefix=%{_prefix} --libdir=%{_libdir} --libexecdir=%{_libexecdir} \
    -Dpython=%{__python3} -Dprivate_modules=%{private_dir} \
    -Despeak_data=%{_datadir}/espeak-ng-data \
    -Dkeyd_service=true
meson compile -C build -j %{_smp_build_ncpus}

%install
meson install -C build --no-rebuild --destdir=%{buildroot}
# The installed launcher invokes the interpreter explicitly.
find %{buildroot}%{_datadir}/linda -name '*.py' -exec chmod 0644 {} +
sed -i '1{/^#!/d;}' %{buildroot}%{_datadir}/linda/linda.py
# Fedora's find-lang.sh has the same locale-deletion behaviour the OBS
# recipe works around: Linda can select languages in its own settings
# that the filesystem package does not carry, so list the catalogs
# explicitly instead of using %%find_lang.
for catalog in %{buildroot}%{_datadir}/locale/*/LC_MESSAGES/linda.mo; do
    path=${catalog#%{buildroot}}
    directory=${path%/LC_MESSAGES/*}
    language=${directory##*/}
    if [ ! -d "$directory" ]; then
        echo "%%dir $directory"
        echo "%%dir $directory/LC_MESSAGES"
    fi
    echo "%%lang(${language%%_*}) $path"
done > linda.lang

%check
meson test -C build --no-rebuild --print-errorlogs --suite portable --suite packaging
%{__python3} -I -B %{buildroot}%{_datadir}/linda/linda.py --help >/dev/null
test -s %{_datadir}/mathcat/Rules/Languages/en/SimpleSpeak_Rules.yaml
test ! -e %{buildroot}%{_datadir}/linda/mathcatAssets
test -s %{buildroot}%{_datadir}/linda/cldr/en.dic
test -s %{buildroot}%{_datadir}/locale/af_ZA/LC_MESSAGES/linda.mo
test -s %{buildroot}%{_datadir}/doc/linda/en/userGuide.html

%pre keyd
%sysusers_create_package linda-keyd %{SOURCE2}

%post keyd
%systemd_post linda-keyd.service

%preun keyd
%systemd_preun linda-keyd.service

%postun keyd
%systemd_postun linda-keyd.service

%files -f linda.lang
%license %{_defaultlicensedir}/linda
%{_bindir}/linda
%dir %{_libdir}/linda
%{_libdir}/linda/*.so
%{_datadir}/linda
%{_datadir}/doc/linda
%{_datadir}/applications/linda.desktop
%{_datadir}/metainfo/io.github.mudb0y.linda.metainfo.xml
%{_datadir}/mime/packages/linda-mime.xml
%{_mandir}/man1/linda.1*
%{_mandir}/man1/linda-say.1*
# GDM reads the login screen without the optional keyboard service.
%{_prefix}/lib/linda-gdm
%{_userunitdir}/linda-gdm.service
%dir %{_userunitdir}/gnome-session@gnome-login.target.d
%{_userunitdir}/gnome-session@gnome-login.target.d/50-linda.conf
%dir %{_datadir}/gdm
%dir %{_datadir}/gdm/greeter
%dir %{_datadir}/gdm/greeter/autostart
%{_datadir}/gdm/greeter/autostart/linda-gdm.desktop
%{_datadir}/polkit-1/actions/io.github.mudb0y.linda.gdm.policy

%{_userunitdir}/linda-plasma.service
%{_userunitdir}/linda-plasma-orca.service
%dir %{_userunitdir}/plasma-login-wayland.target.d
%{_userunitdir}/plasma-login-wayland.target.d/50-linda.conf

%files keyd
%license copying.txt
%{_libexecdir}/linda
%{_unitdir}/linda-keyd.service
%{_sysusersdir}/linda-keyd.conf
%{_modulesloaddir}/linda-keyd.conf
%{_datadir}/polkit-1/actions/io.github.mudb0y.linda.keyd.policy
%{_datadir}/selinux/packages/linda-keyd.cil

%changelog
* Wed Dec 30 2026 Boo15mario - 2026.3.1+git20261229062010.ca81ee54b4-1
- Pull getlinda/linda ca81ee54b4737e2980b9e3a72fbac009a71bd1a2.
- Build the rewritten native engine and keyboard service in C++ against
  system libraries; remove Rust, clang and the cargo vendor source.
- Include Plasma Login Manager units/drop-in and LightDM templates.
- Match the OBS snapshot Version; retain wxPython 4.3.2 / MathCAT 0.7.2.

* Wed Dec 23 2026 Boo15mario
- Fedora port of the upstream OBS recipe: screen reader and the optional
  keyboard service, built from the LNVDA fork for Access OS.