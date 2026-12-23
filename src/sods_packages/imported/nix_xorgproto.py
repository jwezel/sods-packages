# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.pkgs.buildsystems import meson_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package

nix_xorgproto = package(
  name='xorgproto',
  version='2025.1',
  source=origin(
    name='xorgproto-2025.1.tar.xz',
    sha256='1s38fskf23wnh4d3i104biq7g0jjbhz9r3425n5dyy05diqqr2an',
    url='https://xorg.freedesktop.org/releases/individual/proto/xorgproto-2025.1.tar.xz',
    urls=(
      'https://xorg.freedesktop.org/releases/individual/proto/xorgproto-2025.1.tar.xz',
      'https://ftp.x.org/archive/individual/proto/xorgproto-2025.1.tar.xz',
    ),
  ),
  build_system=meson_build_system,
  impure_host_toolchain=True,
  synopsis='X.Org X11 protocol headers',
  home_page='https://gitlab.freedesktop.org/xorg/proto/xorgproto',
  license='MIT',
)
