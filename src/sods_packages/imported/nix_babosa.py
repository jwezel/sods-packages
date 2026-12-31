# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_babosa = package(
  name='babosa',
  version='1.0.4',
  source=origin(
    name='babosa-1.0.4.gem',
    sha256='16dwqn33kmxkqkv51cwiikdkbrdjfsymlnc0rgbjwilmym8a9phq',
    url='https://rubygems.org/downloads/babosa-1.0.4.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='A library for creating slugs. Babosa an extraction and improvement of the     string code from FriendlyId, intended to help developers create similar     libraries or plugins.',
  home_page='http://github.com/norman/babosa',
  license='MIT',
)
