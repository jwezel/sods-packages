# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_fastimage = package(
  name='fastimage',
  version='2.4.0',
  source=origin(
    name='fastimage-2.4.0.gem',
    sha256='1s67b9n7ki3iaycypq8sh02377gjkaxadg4dq53bpgfk4xg3gkjz',
    url='https://rubygems.org/downloads/fastimage-2.4.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='FastImage finds the size or type of an image given its uri by fetching as little as needed.',
  home_page='http://github.com/sdsykes/fastimage',
  license='MIT',
)
