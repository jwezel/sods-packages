# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package

nix_libffi = package(
  name='libffi',
  version='3.8.1',
  source=origin(
    name='libffi-3.8.1.tar.gz',
    sha256='0h7fawvp0iajldqvrs4jc633wsxchmihqla8dhcc6pncjk07ks41',
    url='https://github.com/libffi/libffi/releases/download/v3.8.1/libffi-3.8.1.tar.gz',
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check'),
  impure_host_toolchain=True,
  synopsis='Foreign function interface library',
  home_page='https://sourceware.org/libffi/',
  license='MIT',
)
