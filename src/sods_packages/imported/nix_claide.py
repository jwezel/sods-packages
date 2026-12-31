# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_claide = package(
  name='claide',
  version='1.1.0',
  source=origin(
    name='claide-1.1.0.gem',
    sha256='0bpqhc0kqjp1bh9b7ffc395l9gfls0337rrhmab4v46ykl45qg3d',
    url='https://rubygems.org/downloads/claide-1.1.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='A small command-line interface framework.',
  home_page='https://github.com/CocoaPods/CLAide',
  license='MIT',
)
