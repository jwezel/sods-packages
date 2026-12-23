# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_libxml2 import nix_libxml2

_LIBXSLT_FLAGS = (Text('--without-python'),)

nix_libxslt = package(
  name='libxslt',
  version='1.1.45',
  source=origin(
    name='libxslt-1.1.45.tar.xz',
    sha256='0vi1bpp35rhrxaj2q1k52ks94bbn28r1ncjhqm2nml64362fdkws',
    url='https://download.gnome.org/sources/libxslt/1.1/libxslt-1.1.45.tar.xz',
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check'),
  configure_flags=_LIBXSLT_FLAGS,
  inputs=(nix_libxml2,),
  impure_host_toolchain=True,
  synopsis='XSLT C library',
  home_page='https://gitlab.gnome.org/GNOME/libxslt',
  license='MIT',
)
