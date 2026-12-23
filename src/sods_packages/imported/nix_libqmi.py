# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import meson_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_glib import nix_glib
from sods_packages.imported.nix_libffi import nix_libffi
from sods_packages.imported.nix_libqrtr_glib import nix_libqrtr_glib
from sods_packages.imported.nix_pcre2 import nix_pcre2
from sods_packages.imported.nix_zlib import nix_zlib

_LIBQMI_FLAGS = (
  Text('-Dcollection=minimal'),
  Text('-Dfirmware_update=false'),
  Text('-Dmbim_qmux=false'),
  Text('-Dmm_runtime_check=false'),
  Text('-Dqrtr=true'),
  Text('-Drmnet=false'),
  Text('-Dudev=false'),
  Text('-Dintrospection=false'),
  Text('-Dgtk_doc=false'),
  Text('-Dman=false'),
  Text('-Dbash_completion=false'),
  Text('-Dfuzzer=false'),
)

nix_libqmi = package(
  name='libqmi',
  version='1.38.0',
  source=origin(
    name='libqmi-1.38.0.tar.gz',
    sha256='06jg0qzfvx712pn7p1qvf56hrivn44j37ks4qj2l5xmnlx9x6b3l',
    url=(
      'https://gitlab.freedesktop.org/api/v4/projects/'
      'mobile-broadband%2Flibqmi/repository/archive.tar.gz?sha=1.38.0'
    ),
    urls=(
      'https://gitlab.freedesktop.org/api/v4/projects/'
      'mobile-broadband%2Flibqmi/repository/archive.tar.gz?sha=1.38.0',
    ),
  ),
  build_system=meson_build_system,
  configure_flags=_LIBQMI_FLAGS,
  inputs=(
    nix_glib,
    nix_libqrtr_glib,
    nix_pcre2,
    nix_libffi,
    nix_zlib,
  ),
  impure_host_toolchain=True,
  synopsis='Library to control QMI devices',
  home_page='https://gitlab.freedesktop.org/mobile-broadband/libqmi',
  license='GPL-2.0-or-later OR LGPL-2.1-or-later',
)
