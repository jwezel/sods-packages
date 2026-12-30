# Manually adjusted to use the Ruby gem build system for the upstream gem.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_thor = package(
  name='thor',
  version='1.4.0',
  source=origin(
    name='thor-1.4.0.gem',
    sha256='0gcarlmpfbmqnjvwfz44gdjhcmm634di7plcx2zdgwdhrhifhqw7',
    url='https://rubygems.org/gems/thor-1.4.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Thor is a toolkit for building powerful command-line interfaces.',
  home_page='http://whatisthor.com/',
  license='MIT',
)
