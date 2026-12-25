# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import bash, zlib
from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_openssl_gclient import nix_openssl_gclient

# Match Nixpkgs' minimal interpreter: skip ensurepip (zlib is not built in this
# minimal configuration) and the test modules, and do not run a ``make check``
# target that Python's Makefile does not provide.
nix_python3_minimal = package(
  name='python3-minimal',
  version='3.14.10',
  source=origin(
    name='Python-3.14.10.tar.xz',
    sha256='0ci0nz2s564zgmhc419bzhsxdbjk3ls3x6fqhhkzbgls25bllhfy',
    url='https://www.python.org/ftp/python/3.14.10/Python-3.14.10.tar.xz',
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check'),
  configure_flags=(
    Text('--without-ensurepip'),
    Text('--disable-test-modules'),
  ),
  outputs=('out', 'debug'),
  inputs=(
    bash,
    zlib,
    nix_openssl_gclient,
  ),
  impure_host_toolchain=True,
  synopsis='High-level dynamically-typed programming language',
  home_page='https://www.python.org',
  license='Python-2.0',
)
