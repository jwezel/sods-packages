# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_json_2_21_1 = package(
  name='json-2.21.1',
  version='2.21.1',
  source=origin(
    name='json-2.21.1.gem',
    sha256='10q54a0dkm0050n0zzqiv2ln8w931wszybbhym1i8r4mbpvkv90k',
    url='https://rubygems.org/downloads/json-2.21.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='JSON Implementation for Ruby',
  home_page='https://github.com/ruby/json',
  license='Ruby',
)
