# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package

nix_zlib = package(
  name='zlib-sods',
  version='1.4',
  source=origin(
    name='zlib-1.4.tar.gz',
    sha256='116mda8rl6a9nmv1pxalw33vr8mqalmx1gdd0jf78yk7hfbibp82',
    url='https://github.com/madler/zlib/releases/download/v1.4/zlib-1.4.tar.gz',
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check'),
  impure_host_toolchain=True,
  synopsis='Compression library',
  home_page='https://zlib.net/',
  license='Zlib',
)
