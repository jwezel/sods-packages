# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_naturally = package(
  name='naturally',
  version='2.2.1',
  source=origin(
    name='naturally-2.2.1.gem',
    sha256='04x1nkx6gkqzlc4phdvq05v3vjds6mgqhjqzqpcs6vdh5xyqrf59',
    url='https://rubygems.org/downloads/naturally-2.2.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Natural Sorting with support for legal numbering, course numbers, and other number/letter mixes.',
  home_page='http://github.com/public-law/naturally',
  license='MIT',
)
