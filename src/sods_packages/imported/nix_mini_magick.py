# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_mini_magick = package(
  name='mini_magick',
  version='4.13.2',
  source=origin(
    name='mini_magick-4.13.2.gem',
    sha256='1nfxjpmka12ihbwd87d5k2hh7d2pv3aq95x0l2lh8gca1s72bmki',
    url='https://rubygems.org/downloads/mini_magick-4.13.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Manipulate images with minimal use of memory via ImageMagick',
  home_page='https://github.com/minimagick/minimagick',
  license='MIT',
)
