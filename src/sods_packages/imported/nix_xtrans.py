# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package

nix_xtrans = package(
  name='xtrans',
  version='1.6.0',
  source=origin(
    name='xtrans-1.6.0.tar.xz',
    sha256='14ly6m6ww8rl45fdmlf58m0l1ihfji936ncx7lbiligjdcbfmbzs',
    url='https://xorg.freedesktop.org/releases/individual/lib/xtrans-1.6.0.tar.xz',
    urls=(
      'https://xorg.freedesktop.org/releases/individual/lib/xtrans-1.6.0.tar.xz',
      'https://ftp.x.org/archive/individual/lib/xtrans-1.6.0.tar.xz',
    ),
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check'),
  impure_host_toolchain=True,
  synopsis='X transport library',
  home_page='https://gitlab.freedesktop.org/xorg/lib/libxtrans',
  license='MIT',
)
