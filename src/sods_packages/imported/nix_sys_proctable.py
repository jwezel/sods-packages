# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ffi import nix_ffi
from sods_packages.imported.nix_ruby import nix_ruby

nix_sys_proctable = package(
  name='sys-proctable',
  version='1.3.0',
  source=origin(
    name='sys-proctable-1.3.0.gem',
    sha256='0m3fj6j1qpfszqnsvr6wpak0d9vw5ggylaqkalhl3m50kbbimxii',
    url='https://rubygems.org/downloads/sys-proctable-1.3.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ffi,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='An interface for collecting information about the system and running processes',
  home_page='https://github.com/djberg96/sys-proctable',
  license='Apache-2.0',
)
