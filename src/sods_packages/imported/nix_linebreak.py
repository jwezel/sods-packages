# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_linebreak = package(
  name='linebreak',
  version='2.0.1',
  source=origin(
    name='linebreak-2.0.1.gem',
    sha256='0362jhjhjcf0yr3k7bfqk4ai9yybm4985x7h1rwq4b7kvzk77pqj',
    url='https://rubygems.org/downloads/linebreak-2.0.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Easy linebreak system conversion library',
  home_page='http://github.com/aef/linebreak',
  license='ISC',
)
