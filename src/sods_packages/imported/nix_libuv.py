# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_libtool import nix_libtool
from sods_packages.imported.nix_autoconf import nix_autoconf
from sods_packages.imported.nix_automake import nix_automake
from sods_packages.imported.nix_gnum4 import nix_gnum4

nix_libuv = package(
  name='libuv',
  version='1.53.0',
  source=origin(
    name='source',
    sha256='1f59sbmiwy5m7zr4508lics0nryi4s6a189i4byf72fzld5lnb80',
    url='https://github.com/libuv/libuv/archive/refs/tags/v1.53.0.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check'),
  outputs=('out', 'dev', 'debug'),
  inputs=(
    nix_libtool,
    nix_autoconf,
    nix_automake,
    nix_gnum4,
  ),
  impure_host_toolchain=True,
  synopsis='Multi-platform support library with a focus on asynchronous I/O',
  home_page='https://libuv.org/',
  license='MIT OR ISC OR BSD-2-Clause OR BSD-3-Clause OR CC-BY-4.0',
)
