# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_uri_1_1_1 = package(
  name='uri-1.1.1',
  version='1.1.1',
  source=origin(
    name='uri-1.1.1.gem',
    sha256='1ijpbj7mdrq7rhpq2kb51yykhrs2s54wfs6sm9z3icgz4y6sb7rp',
    url='https://rubygems.org/downloads/uri-1.1.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='URI is a module providing classes to handle Uniform Resource Identifiers',
  home_page='https://github.com/ruby/uri',
  license='Ruby BSD-2-Clause',
)
