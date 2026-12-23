# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_xorgproto import nix_xorgproto

nix_libxau = package(
  name='libxau',
  version='1.0.12',
  source=origin(
    name='libXau-1.0.12.tar.xz',
    sha256='1yy0gx3psxyjcj284xhh44labav7b5zs7gcrks9xi6nklggy9l3l',
    url='https://xorg.freedesktop.org/releases/individual/lib/libXau-1.0.12.tar.xz',
    urls=(
      'https://xorg.freedesktop.org/releases/individual/lib/libXau-1.0.12.tar.xz',
      'https://ftp.x.org/archive/individual/lib/libXau-1.0.12.tar.xz',
    ),
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check'),
  inputs=(nix_xorgproto,),
  impure_host_toolchain=True,
  synopsis='X11 authorization library',
  home_page='https://gitlab.freedesktop.org/xorg/lib/libxau',
  license='MIT',
)
