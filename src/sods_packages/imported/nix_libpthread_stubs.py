# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package

nix_libpthread_stubs = package(
  name='libpthread-stubs',
  version='0.5',
  source=origin(
    name='libpthread-stubs-0.5.tar.xz',
    sha256='1g224hyy694jch54357zc895z46r90xs193hg4m7rfnfxinmdnjr',
    url='https://xorg.freedesktop.org/releases/individual/lib/libpthread-stubs-0.5.tar.xz',
    urls=(
      'https://xorg.freedesktop.org/releases/individual/lib/libpthread-stubs-0.5.tar.xz',
      'https://ftp.x.org/archive/individual/lib/libpthread-stubs-0.5.tar.xz',
    ),
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check'),
  impure_host_toolchain=True,
  synopsis='Weak aliases for pthread functions',
  home_page='https://gitlab.freedesktop.org/xorg/lib/libpthread-stubs',
  license='MIT',
)
