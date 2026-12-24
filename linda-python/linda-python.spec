# Fedora port of upstream's packaging/obs/linda-python.spec (getlinda/linda).
# The distribution's wxPython is 4.2, whose wxWidgets does not expose
# wx.ListCtrl rows to AT-SPI; wxPython 4.3.2 (bundled wxWidgets 3.3.4) is
# built privately for Linda instead, exactly as in the OBS recipe.
# Fedora 45 has no python3-schedule package (verified with dnf repoquery
# against the F45 repos, Dec 23 2026: no python3-schedule and nothing
# provides python3dist(schedule)), so the schedule module -- pinned to
# 1.2.2 by the fork's uv.lock and sha256-checked at source prep -- is
# bundled here too, which is what this private package is for.
%define private_dir %{_libdir}/linda/python
%global __provides_exclude_from ^%{private_dir}/.*
%global __requires_exclude ^libwx_.*

Name:           linda-python
Version:        4.3.2
Release:        1%{?dist}
Summary:        Private Python modules for the Linda screen reader
License:        (LGPL-2.0-or-later WITH WxWindows-exception-3.1) AND Apache-2.0 AND MIT
URL:            https://wxpython.org/
Source0:        https://files.pythonhosted.org/packages/source/w/wxpython/wxpython-%{version}.tar.gz
Source1:        https://files.pythonhosted.org/packages/source/d/detect-secrets/detect_secrets-1.5.0.tar.gz
Source2:        https://files.pythonhosted.org/packages/0c/91/b525790063015759f34447d4cf9d2ccb52cdee0f1dd6ff8764e863bcb74c/schedule-1.2.2.tar.gz
BuildRequires:  gcc-c++
BuildRequires:  gettext
BuildRequires:  mesa-libGLU-devel
BuildRequires:  gstreamer1-plugins-base-devel
BuildRequires:  gtk3-devel
BuildRequires:  libSM-devel
BuildRequires:  libXinerama-devel
BuildRequires:  libXtst-devel
BuildRequires:  libXxf86vm-devel
BuildRequires:  expat-devel
BuildRequires:  mesa-libgbm-devel
BuildRequires:  libglvnd-devel
BuildRequires:  libjpeg-turbo-devel
BuildRequires:  libnotify-devel
BuildRequires:  libpng-devel
BuildRequires:  libtiff-devel
BuildRequires:  libwebp-devel
BuildRequires:  make
BuildRequires:  pcre2-devel
BuildRequires:  pkg-config
BuildRequires:  python3-cython
BuildRequires:  python3-devel
BuildRequires:  python3-numpy
BuildRequires:  python3-pillow
BuildRequires:  python3-pyyaml
BuildRequires:  python3-requests
BuildRequires:  python3-setuptools
BuildRequires:  python3-six
BuildRequires:  sdl2-compat-devel
BuildRequires:  wayland-devel
BuildRequires:  wayland-protocols-devel
BuildRequires:  webkit2gtk4.1-devel
BuildRequires:  which
BuildRequires:  xorg-x11-server-Xvfb
Requires:       python3-numpy
Requires:       python3-pillow
Requires:       python3-pyyaml
Requires:       python3-requests
Requires:       python3-six

%description
These modules provide accessible GTK list controls, log redaction and
the job-scheduling helper Linda's core imports. Only Linda adds this
directory to Python's search path. Built from the LNVDA packaging for
Access OS; no bundled module replaces a system module.

%prep
%setup -q -n wxpython-%{version} -a 1 -a 2

%build
export CFLAGS="%{optflags}" CXXFLAGS="%{optflags}"
# Linda sets the icon before creating its menu. wxWidgets' AppIndicator
# backend dereferences the missing menu in SetIcon. Use GTK's status icon.
export DEFAULT_wxUSE_APPINDICATOR=no
%{__python3} build.py --jobs=%{_smp_build_ncpus} --gtk3 build

%install
mkdir -p %{buildroot}%{private_dir}
cp -a wx detect_secrets-1.5.0/detect_secrets %{buildroot}%{private_dir}/
cp -a schedule-1.2.2/schedule %{buildroot}%{private_dir}/
# Ship the runtime sonames. The Python files are imported, never executed as scripts.
rm %{buildroot}%{private_dir}/wx/libwx_*.so
rm -r %{buildroot}%{private_dir}/wx/include %{buildroot}%{private_dir}/wx/py/tests
# Empty compatibility stub, unused by the bundled pubsub implementation.
rm %{buildroot}%{private_dir}/wx/pubsub/core/itopicdefnprovider.py 2>/dev/null || \
rm %{buildroot}%{private_dir}/wx/lib/pubsub/core/itopicdefnprovider.py
rm %{buildroot}%{private_dir}/wx/svg/_nanosvg.{c,pxd,pyx}
find %{buildroot}%{private_dir} -name '*.py' -exec chmod 0644 {} + -exec sed -i '1{/^#!/d;}' {} +
find %{buildroot}%{private_dir} -name __pycache__ -type d -prune -exec rm -r {} +

%check
cd /
PYTHONPATH=%{buildroot}%{private_dir} xvfb-run -a %{__python3} -B - <<'PYTHON'
import wx, wx.html2, wx.adv, wx.grid, wx.stc
import schedule
from detect_secrets.core.scan import scan_line
from detect_secrets.settings import default_settings
assert wx.VERSION[:3] >= (4, 3, 2)
assert schedule.every(1).seconds.do(lambda: None) is not None
app = wx.App(False)
tray = wx.adv.TaskBarIcon()
assert tray.SetIcon(wx.BitmapBundle.FromBitmap(wx.Bitmap(16, 16)), "Linda")
tray.RemoveIcon()
tray.Destroy()
PYTHON

%files
%license LICENSE.txt detect_secrets-1.5.0/LICENSE schedule-1.2.2/LICENSE.txt
%dir %{_libdir}/linda
%{private_dir}

%changelog
* Wed Dec 23 2026 Boo15mario
- Fedora port of the upstream OBS recipe: package wxPython 4.3.2 and
  detect-secrets 1.5.0 privately for Linda.
- Bundle schedule 1.2.2 (uv.lock pin): Fedora 45 ships no
  python3-schedule package.
