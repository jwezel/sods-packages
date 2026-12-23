# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package

_LIBXML2_FLAGS = (
  Text('--without-python'),
  Text('--without-lzma'),
  Text('--without-icu'),
)

nix_libxml2 = package(
  name='libxml2',
  version='2.15.4',
  source=origin(
    name='libxml2-2.15.4.tar.xz',
    sha256='08c82d04kx5g9lvq5n1bp67060yvfxrmripvycj0f1yrh78py24q',
    url='https://download.gnome.org/sources/libxml2/2.15/libxml2-2.15.4.tar.xz',
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check'),
  configure_flags=_LIBXML2_FLAGS,
  impure_host_toolchain=True,
  synopsis='XML C parser and toolkit',
  home_page='https://gitlab.gnome.org/GNOME/libxml2',
  license='MIT',
)
