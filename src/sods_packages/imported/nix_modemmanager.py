# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import meson_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_dbus import nix_dbus
from sods_packages.imported.nix_glib import nix_glib
from sods_packages.imported.nix_libffi import nix_libffi
from sods_packages.imported.nix_libxml2 import nix_libxml2
from sods_packages.imported.nix_libxslt import nix_libxslt
from sods_packages.imported.nix_pcre2 import nix_pcre2
from sods_packages.imported.nix_zlib import nix_zlib

_MODEM_MANAGER_FLAGS = (
  Text('-Dudev=false'),
  Text('-Dudevdir=/var/lib'),
  Text('-Dexamples=false'),
  Text('-Dtests=false'),
  Text('-Dpolkit=no'),
  Text('-Dsystemdsystemunitdir=no'),
  Text('-Dsystemd_suspend_resume=false'),
  Text('-Dsystemd_journal=false'),
  Text('-Dmbim=false'),
  Text('-Dqmi=false'),
  Text('-Dqrtr=false'),
  Text('-Dintrospection=false'),
  Text('-Dvapi=false'),
  Text('-Dman=false'),
  Text('-Dgtk_doc=false'),
  Text('-Dbash_completion=false'),
  Text('-Dfuzzer=false'),
)

nix_modemmanager = package(
  name='modemmanager',
  version='1.24.2',
  source=origin(
    name='modemmanager-1.24.2.tar.gz',
    sha256='0ab7bg70k2f2fc3a0fqvym5lih49k70kzglm5zlx8n74mqka06k9',
    url=(
      'https://gitlab.freedesktop.org/api/v4/projects/'
      'mobile-broadband%2FModemManager/repository/archive.tar.gz?sha=1.24.2'
    ),
    urls=(
      'https://gitlab.freedesktop.org/api/v4/projects/'
      'mobile-broadband%2FModemManager/repository/archive.tar.gz?sha=1.24.2',
    ),
  ),
  build_system=meson_build_system,
  configure_flags=_MODEM_MANAGER_FLAGS,
  inputs=(
    nix_glib,
    nix_dbus,
    nix_libxslt,
    nix_libxml2,
    nix_pcre2,
    nix_libffi,
    nix_zlib,
  ),
  impure_host_toolchain=True,
  synopsis='Mobile broadband modem management service',
  home_page='https://www.freedesktop.org/wiki/Software/ModemManager/',
  license='GPL-2.0-or-later',
)
