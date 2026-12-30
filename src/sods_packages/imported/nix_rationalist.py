# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_rationalist = package(
  name='rationalist',
  version='2.0.1',
  source=origin(
    name='rationalist-2.0.1.gem',
    sha256='1zydr81pc63m7i5f5s51ryksv3g2qya5pd42s09v9ixk3fddpxgi',
    url='https://rubygems.org/downloads/rationalist-2.0.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Print rational numbers as fractions',
  home_page='https://github.com/janlelis/rationalist',
  license='MIT',
)
