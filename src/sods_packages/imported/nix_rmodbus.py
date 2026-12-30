# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_digest_crc import nix_digest_crc
from sods_packages.imported.nix_ruby import nix_ruby

nix_rmodbus = package(
  name='rmodbus',
  version='2.1.3',
  source=origin(
    name='rmodbus-2.1.3.gem',
    sha256='02rmbckx0dyp9ry6m5gbzfk5l64x74s9swqa3ygd14a21z46vqvq',
    url='https://rubygems.org/downloads/rmodbus-2.1.3.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_digest_crc,
  ),
  impure_host_toolchain=True,
  synopsis='RModBus - free implementation of protocol ModBus',
  home_page='https://github.com/rmodbus/rmodbus',
  license='BSD-3-Clause',
)
