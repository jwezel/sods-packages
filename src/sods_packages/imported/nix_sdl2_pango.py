# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_glib import nix_glib
from sods_packages.imported.nix_libffi import nix_libffi
from sods_packages.imported.nix_pcre2 import nix_pcre2
from sods_packages.imported.nix_sdl2 import nix_sdl2
from sods_packages.ubuntu import (
  datrie,
  fontconfig,
  fontconfig_dev,
  freetype,
  freetype_dev,
  graphite2,
  harfbuzz,
  harfbuzz_dev,
  pango,
  pango_dev,
  pangoft2,
  thai,
)

nix_sdl2_pango = package(
  name='sdl2-pango',
  version='2.1.5',
  source=origin(
    name='source',
    sha256='0ivngl3bsy2aq8pqdh96nzrfnln6linz50mp5bpb9wv2bk5gj8pi',
    url='https://github.com/markuskimius/SDL2_Pango/archive/v2.1.5.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=gnu_build_system,
  outputs=('out', 'dev'),
  inputs=(
    nix_sdl2,
    nix_glib,
    nix_pcre2,
    nix_libffi,
    pango_dev,
    pango,
    pangoft2,
    harfbuzz_dev,
    harfbuzz,
    thai,
    datrie,
    graphite2,
    freetype_dev,
    freetype,
    fontconfig_dev,
    fontconfig,
  ),
  impure_host_toolchain=True,
  synopsis=(
    'Library for graphically rendering internationalized and tagged text in '
    'SDL2 using TrueType fonts'
  ),
  home_page='https://github.com/markuskimius/SDL2_Pango',
  license='LGPL-2.1-or-later',
)
