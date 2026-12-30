# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_webrick = package(
  name='webrick',
  version='1.9.2',
  source=origin(
    name='webrick-1.9.2.gem',
    sha256='0ca1hr2rxrfw7s613rp4r4bxb454i3ylzniv9b9gxpklqigs3d5y',
    url='https://rubygems.org/downloads/webrick-1.9.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='HTTP server toolkit',
  home_page='https://github.com/ruby/webrick',
  license='Ruby',
)
