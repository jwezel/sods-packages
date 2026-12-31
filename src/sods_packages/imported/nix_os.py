# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_os = package(
  name='os',
  version='1.1.4',
  source=origin(
    name='os-1.1.4.gem',
    sha256='0gwd20smyhxbm687vdikfh1gpi96h8qb1x28s2pdcysf6dm6v0ap',
    url='https://rubygems.org/downloads/os-1.1.4.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='The OS gem allows for some useful and easy functions, like OS.windows? (=> true or false) OS.bits ( => 32 or 64) etc"',
  home_page='http://github.com/rdp/os',
  license='MIT',
)
