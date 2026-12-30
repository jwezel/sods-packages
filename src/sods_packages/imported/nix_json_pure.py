# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_json_pure = package(
  name='json_pure',
  version='2.8.1',
  source=origin(
    name='json_pure-2.8.1.gem',
    sha256='1kks889ymaq5xqvj18qamar3il8m3dnnaf6cij0a0kwxp8lpk1va',
    url='https://rubygems.org/downloads/json_pure-2.8.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='JSON Implementation for Ruby',
  home_page='http://flori.github.com/json',
  license='Ruby',
)
