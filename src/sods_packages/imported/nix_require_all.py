# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_require_all = package(
  name='require_all',
  version='2.0.0',
  source=origin(
    name='require_all-2.0.0.gem',
    sha256='0sjf2vigdg4wq7z0xlw14zyhcz4992s05wgr2s58kjgin12bkmv8',
    url='https://rubygems.org/downloads/require_all-2.0.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='A wonderfully simple way to load Ruby code',
  home_page='http://github.com/jarmo/require_all',
  license='MIT',
)
