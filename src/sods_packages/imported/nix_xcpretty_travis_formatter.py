# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby
from sods_packages.imported.nix_xcpretty import nix_xcpretty

nix_xcpretty_travis_formatter = package(
  name='xcpretty-travis-formatter',
  version='1.0.1',
  source=origin(
    name='xcpretty-travis-formatter-1.0.1.gem',
    sha256='14rg4f70klrs910n7rsgfa4dn8s2qyny55194ax2qyyb2wpk7k5a',
    url='https://rubygems.org/downloads/xcpretty-travis-formatter-1.0.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_xcpretty,
  ),
  impure_host_toolchain=True,
  synopsis='Formatter for xcpretty customized to provide pretty output on TravisCI',
  home_page='https://github.com/kattrali/xcpretty-travis-formatter',
  license='MIT',
)
