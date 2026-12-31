# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_sysrandom = package(
  name='sysrandom',
  version='1.0.5',
  source=origin(
    name='sysrandom-1.0.5.gem',
    sha256='0x8yryf6migjnkfwr8dxgx1qyzhvajgha60hr5mgfkn65qyarhas',
    url='https://rubygems.org/downloads/sysrandom-1.0.5.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Sysrandom generates secure random numbers using /dev/urandom, getrandom(), etc',
  home_page='https://github.com/cryptosphere/sysrandom',
  license='ISC',
)
