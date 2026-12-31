# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_iostruct = package(
  name='iostruct',
  version='0.7.0',
  source=origin(
    name='iostruct-0.7.0.gem',
    sha256='1774p81hdx9wd678g4mnaffdhs1340zvvq7h8l80x6mplgz2ygz9',
    url='https://rubygems.org/downloads/iostruct-0.7.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='A Struct that can read/write itself from/to IO-like objects',
  home_page='http://github.com/zed-0xff/iostruct',
  license='MIT',
)
