# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.pkgs.buildsystems import meson_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_glib import nix_glib
from sods_packages.imported.nix_libffi import nix_libffi
from sods_packages.imported.nix_pcre2 import nix_pcre2
from sods_packages.imported.nix_zlib import nix_zlib

nix_libslirp = package(
  name='libslirp',
  version='4.9.8',
  source=origin(
    name='source',
    sha256='1hnpigcys45663cb6cxmf6400y25hgyag38i8xy433yjadk75wim',
    url=(
      'https://gitlab.freedesktop.org/api/v4/projects/'
      'slirp%2Flibslirp/repository/archive.tar.gz?sha=refs%2Ftags%2Fv4.9.8'
    ),
    recursive=True,
    directory=True,
  ),
  build_system=meson_build_system,
  inputs=(nix_glib, nix_pcre2, nix_libffi, nix_zlib),
  impure_host_toolchain=True,
  synopsis='General purpose TCP-IP emulator',
  home_page='https://gitlab.freedesktop.org/slirp/libslirp',
  license='BSD-3-Clause',
)
