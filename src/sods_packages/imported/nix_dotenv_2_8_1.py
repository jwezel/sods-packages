# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_dotenv_2_8_1 = package(
  name='dotenv-2.8.1',
  version='2.8.1',
  source=origin(
    name='dotenv-2.8.1.gem',
    sha256='1n0pi8x8ql5h1mijvm8lgn6bhq4xjb5a500p5r1krq4s6j9lg565',
    url='https://rubygems.org/downloads/dotenv-2.8.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Loads environment variables from `.env`.',
  home_page='https://github.com/bkeepers/dotenv',
  license='MIT',
)
