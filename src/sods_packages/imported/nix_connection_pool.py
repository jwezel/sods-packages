# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_connection_pool = package(
  name='connection_pool',
  version='2.4.1',
  source=origin(
    name='connection_pool-2.4.1.gem',
    sha256='1x32mcpm2cl5492kd6lbjbaf17qsssmpx9kdyr7z1wcif2cwyh0g',
    url='https://rubygems.org/downloads/connection_pool-2.4.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Generic connection pool for Ruby',
  home_page='https://github.com/mperham/connection_pool',
  license='MIT',
)
