# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_xorgproto import nix_xorgproto

nix_libxdmcp = package(
  name='libxdmcp',
  version='1.1.5',
  source=origin(
    name='libXdmcp-1.1.5.tar.xz',
    sha256='1312l8x3asib77wgf123w3nbabnky61mb6pnmmqapbf350l259fq',
    url='https://xorg.freedesktop.org/releases/individual/lib/libXdmcp-1.1.5.tar.xz',
    urls=(
      'https://xorg.freedesktop.org/releases/individual/lib/libXdmcp-1.1.5.tar.xz',
      'https://ftp.x.org/archive/individual/lib/libXdmcp-1.1.5.tar.xz',
    ),
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check'),
  inputs=(nix_xorgproto,),
  impure_host_toolchain=True,
  synopsis='X11 display manager control protocol library',
  home_page='https://gitlab.freedesktop.org/xorg/lib/libxdmcp',
  license='MIT',
)
