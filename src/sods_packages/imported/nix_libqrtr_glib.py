# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import meson_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_glib import nix_glib
from sods_packages.imported.nix_libffi import nix_libffi
from sods_packages.imported.nix_pcre2 import nix_pcre2
from sods_packages.imported.nix_zlib import nix_zlib

_LIBQRTR_GLIB_FLAGS = (
  Text('-Dintrospection=false'),
  Text('-Dgtk_doc=false'),
)

nix_libqrtr_glib = package(
  name='libqrtr-glib',
  version='1.4.0',
  source=origin(
    name='libqrtr-glib-1.4.0.tar.gz',
    sha256='1xb0jkvlgkwa59l2hryh2mg5bkcfd9b2jfdik925chmfnvx6j97j',
    url=(
      'https://gitlab.freedesktop.org/api/v4/projects/'
      'mobile-broadband%2Flibqrtr-glib/repository/archive.tar.gz?sha=1.4.0'
    ),
    urls=(
      'https://gitlab.freedesktop.org/api/v4/projects/'
      'mobile-broadband%2Flibqrtr-glib/repository/archive.tar.gz?sha=1.4.0',
    ),
  ),
  build_system=meson_build_system,
  configure_flags=_LIBQRTR_GLIB_FLAGS,
  inputs=(nix_glib, nix_pcre2, nix_libffi, nix_zlib),
  impure_host_toolchain=True,
  synopsis='GLib-based library to use the Qualcomm IPC Router',
  home_page='https://gitlab.freedesktop.org/mobile-broadband/libqrtr-glib',
  license='LGPL-2.1-or-later',
)
