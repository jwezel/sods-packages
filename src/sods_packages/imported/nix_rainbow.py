# Manually adjusted to install the pure Ruby gem with the ruby-gem build system.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_rainbow = package(
  name='rainbow',
  version='3.1.1',
  source=origin(
    name='rainbow-3.1.1.gem',
    sha256='0smwg4mii0fm38pyb5fddbmrdpifwv22zv3d3px2xx497am93503',
    url='https://rubygems.org/gems/rainbow-3.1.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Print colorized text in Ruby',
  home_page='https://github.com/sickill/rainbow',
  license='MIT',
)
