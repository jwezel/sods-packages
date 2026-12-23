# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package

nix_xcb_proto = package(
  name='xcb-proto',
  version='1.17.0',
  source=origin(
    name='xcb-proto-1.17.0.tar.xz',
    sha256='130lc8jx43s83496nc8jn47zixjcp4abgsz69pvrjiqg279aq6rc',
    url='https://xorg.freedesktop.org/releases/individual/proto/xcb-proto-1.17.0.tar.xz',
    urls=(
      'https://xorg.freedesktop.org/releases/individual/proto/xcb-proto-1.17.0.tar.xz',
      'https://ftp.x.org/archive/individual/proto/xcb-proto-1.17.0.tar.xz',
    ),
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check'),
  impure_host_toolchain=True,
  synopsis='XML-XCB protocol descriptions',
  home_page='https://gitlab.freedesktop.org/xorg/proto/xcbproto',
  license='MIT',
)
