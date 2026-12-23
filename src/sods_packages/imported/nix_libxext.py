# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_libx11 import nix_libx11
from sods_packages.imported.nix_libxau import nix_libxau
from sods_packages.imported.nix_libxcb import nix_libxcb
from sods_packages.imported.nix_libxdmcp import nix_libxdmcp
from sods_packages.imported.nix_xorgproto import nix_xorgproto

nix_libxext = package(
  name='libxext',
  version='1.3.7',
  source=origin(
    name='libXext-1.3.7.tar.xz',
    sha256='0bd3wf8wzhppmp0dgz698vaqky0fp40mvwk8zmxgdb6d6mq3qr3c',
    url='https://xorg.freedesktop.org/releases/individual/lib/libXext-1.3.7.tar.xz',
    urls=(
      'https://xorg.freedesktop.org/releases/individual/lib/libXext-1.3.7.tar.xz',
      'https://ftp.x.org/archive/individual/lib/libXext-1.3.7.tar.xz',
    ),
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check'),
  inputs=(
    nix_libx11,
    nix_libxau,
    nix_libxcb,
    nix_libxdmcp,
    nix_xorgproto,
  ),
  impure_host_toolchain=True,
  synopsis='X11 miscellaneous extension library',
  home_page='https://gitlab.freedesktop.org/xorg/lib/libxext',
  license='MIT',
)
