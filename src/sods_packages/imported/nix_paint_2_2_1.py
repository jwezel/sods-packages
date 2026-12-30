# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_paint_2_2_1 = package(
  name='paint-2.2.1',
  version='2.2.1',
  source=origin(
    name='paint-2.2.1.gem',
    sha256='01fhvxdaqngldqa7r0jgnskr4iv2x2i0n3z28za8j4qszpvlcb7x',
    url='https://rubygems.org/downloads/paint-2.2.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Terminal painter!',
  home_page='https://github.com/janlelis/paint',
  license='MIT',
)
