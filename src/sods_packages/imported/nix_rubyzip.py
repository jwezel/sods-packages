# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_rubyzip = package(
  name='rubyzip',
  version='2.4.1',
  source=origin(
    name='rubyzip-2.4.1.gem',
    sha256='05an0wz87vkmqwcwyh5rjiaavydfn5f4q1lixcsqkphzvj7chxw5',
    url='https://rubygems.org/downloads/rubyzip-2.4.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='rubyzip is a ruby module for reading and writing zip files',
  home_page='http://github.com/rubyzip/rubyzip',
  license='BSD-2-Clause',
)
