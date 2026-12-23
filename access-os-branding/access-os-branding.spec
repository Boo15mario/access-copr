Name:           access-os-branding
Version:        1.1
Release:        1%{?dist}
Summary:        Branding for Access OS, a Fedora Remix

# License is MIT (decision by Alek, 2026-12-21): the artwork repo
# declares MIT, which supersedes the CC0-1.0 the 1.0 Fedora package
# carried. The tarball's LICENSE file carries the MIT text. This
# matches the Tumbleweed edition's access-os-branding 1.1.
License:        MIT
URL:            https://github.com/Boo15mario/access-os-branding
Source0:        %{name}-%{version}.tar.gz

BuildArch:      noarch

%description
Access OS is a Fedora Remix focused on accessibility. This package
ships the project's canonical branding assets: the os-release identity
used by the Access OS live image, the Fedora Remix legal notice, the
Access OS logo artwork, the Access OS wallpaper set (dark, light,
Sound Rings, Braille Dots and Waveform) with GNOME background
metadata, and the GDM theme, which sets the login screen background
to the Braille Dots wallpaper via a dconf system default for the
gdm user.

Access OS is not provided or supported by the Fedora Project.
Official Fedora software is available at https://fedoraproject.org/

%prep
%autosetup -n %{name}-%{version}

%build
# Nothing to build - static assets.

%install
install -Dm0644 os-release %{buildroot}%{_datadir}/%{name}/os-release
install -Dm0644 NOTICE %{buildroot}%{_datadir}/%{name}/NOTICE
install -Dm0644 logos/access-os-logo.svg %{buildroot}%{_datadir}/%{name}/logos/access-os-logo.svg
install -Dm0644 logos/access-os-icon.svg %{buildroot}%{_datadir}/%{name}/logos/access-os-icon.svg
# Wallpaper set: the same payload the Tumbleweed branding 1.1 ships,
# at the standard GNOME locations so the Background panel lists all
# five (the access-os.xml metadata pairs the light and dark originals
# as one entry and lists Sound Rings, Braille Dots and Waveform).
install -Dm0644 wallpapers/wallpaper-dark.png %{buildroot}%{_datadir}/backgrounds/access-os/wallpaper-dark.png
install -Dm0644 wallpapers/wallpaper-light.png %{buildroot}%{_datadir}/backgrounds/access-os/wallpaper-light.png
install -Dm0644 wallpapers/wallpaper-sound-rings.png %{buildroot}%{_datadir}/backgrounds/access-os/wallpaper-sound-rings.png
install -Dm0644 wallpapers/wallpaper-braille-dots.png %{buildroot}%{_datadir}/backgrounds/access-os/wallpaper-braille-dots.png
install -Dm0644 wallpapers/wallpaper-waveform.png %{buildroot}%{_datadir}/backgrounds/access-os/wallpaper-waveform.png
install -Dm0644 wallpapers/access-os.xml %{buildroot}%{_datadir}/gnome-background-properties/access-os.xml
# GDM theme: a dconf keyfile in the gdm database. The greeter runs as
# the gdm user under the gdm dconf profile, so this sets the login
# screen background without patching gnome-shell's theme resources
# (which a gnome-shell update would silently revert).
install -Dm0644 gdm/00-access-os-gdm %{buildroot}%{_sysconfdir}/dconf/db/gdm.d/00-access-os-gdm

%posttrans
# Compile the dconf databases so the gdm keyfile takes effect.
# Guarded: dconf may be absent in minimal install contexts, and the
# Access OS image's config.sh runs dconf update again after all
# packages are installed.
if [ -x %{_bindir}/dconf ]; then
    %{_bindir}/dconf update || :
fi

%files
%license LICENSE
%doc README.md
%{_datadir}/%{name}/
%{_datadir}/backgrounds/access-os/
%{_datadir}/gnome-background-properties/access-os.xml
%config(noreplace) %{_sysconfdir}/dconf/db/gdm.d/00-access-os-gdm

%changelog
* Tue Dec 23 2026 Boo15mario <bala.alek@gmail.com> - 1.1-1
- Add the Access OS wallpaper set (dark, light, Sound Rings, Braille
  Dots, Waveform) under /usr/share/backgrounds/access-os/ with GNOME
  background metadata, matching the Tumbleweed branding 1.1 payload.
- Add the GDM theme: /etc/dconf/db/gdm.d/00-access-os-gdm sets the
  greeter background to the Braille Dots wallpaper.
- License corrected to MIT per the artwork repo (was CC0-1.0 in 1.0).

* Mon Nov 30 2026 Alek Balaberda <bala.alek@gmail.com> - 1.0-1
- Initial branding package: os-release identity, legal notice, logos.
