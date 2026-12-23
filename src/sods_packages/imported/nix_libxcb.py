# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_libpthread_stubs import nix_libpthread_stubs
from sods_packages.imported.nix_libxau import nix_libxau
from sods_packages.imported.nix_libxdmcp import nix_libxdmcp
from sods_packages.imported.nix_xcb_proto import nix_xcb_proto
from sods_packages.imported.nix_xorgproto import nix_xorgproto

nix_libxcb = package(
  name='libxcb',
  version='1.17.0',
  source=origin(
    name='libxcb-1.17.0.tar.xz',
    sha256='0mbdkajqhg0j0zjc9a2z1qyv9mca797ihvifc9qyl3vijscvz7jr',
    url='https://xorg.freedesktop.org/releases/individual/lib/libxcb-1.17.0.tar.xz',
    urls=(
      'https://xorg.freedesktop.org/releases/individual/lib/libxcb-1.17.0.tar.xz',
      'https://ftp.x.org/archive/individual/lib/libxcb-1.17.0.tar.xz',
    ),
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check'),
  inputs=(
    nix_libxau,
    nix_libxdmcp,
    nix_libpthread_stubs,
    nix_xcb_proto,
    nix_xorgproto,
  ),
  impure_host_toolchain=True,
  synopsis='X11 client-side library',
  home_page='https://gitlab.freedesktop.org/xorg/lib/libxcb',
  license='MIT',
)
