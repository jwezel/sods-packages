# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_nio4r = package(
  name='nio4r',
  version='2.7.5',
  source=origin(
    name='nio4r-2.7.5.gem',
    sha256='18fwy5yqnvgixq3cn0h63lm8jaxsjjxkmj8rhiv8wpzv9271d43c',
    url='https://rubygems.org/downloads/nio4r-2.7.5.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='New IO for Ruby',
  home_page='https://github.com/socketry/nio4r',
  license='MIT BSD-2-Clause',
)
