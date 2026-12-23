# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_libpthread_stubs import nix_libpthread_stubs
from sods_packages.imported.nix_libxau import nix_libxau
from sods_packages.imported.nix_libxcb import nix_libxcb
from sods_packages.imported.nix_libxdmcp import nix_libxdmcp
from sods_packages.imported.nix_xorgproto import nix_xorgproto
from sods_packages.imported.nix_xtrans import nix_xtrans

nix_libx11 = package(
  name='libx11',
  version='1.8.14',
  source=origin(
    name='libX11-1.8.14.tar.xz',
    sha256='0l69myqs8xr6785lv2w0a1gw2flz26nkic9j5df6ax3i4538rixv',
    url='https://xorg.freedesktop.org/releases/individual/lib/libX11-1.8.14.tar.xz',
    urls=(
      'https://xorg.freedesktop.org/releases/individual/lib/libX11-1.8.14.tar.xz',
      'https://ftp.x.org/archive/individual/lib/libX11-1.8.14.tar.xz',
    ),
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check'),
  inputs=(
    nix_xtrans,
    nix_libxcb,
    nix_libpthread_stubs,
    nix_libxau,
    nix_libxdmcp,
    nix_xorgproto,
  ),
  impure_host_toolchain=True,
  synopsis='X11 client-side library',
  home_page='https://gitlab.freedesktop.org/xorg/lib/libx11',
  license='MIT',
)
