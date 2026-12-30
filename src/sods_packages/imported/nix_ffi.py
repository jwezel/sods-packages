# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_ffi = package(
  name='ffi',
  version='1.17.4',
  source=origin(
    name='ffi-1.17.4-x86_64-linux-gnu.gem',
    sha256='0bbmph141hwnn3m4k8hx8nhy1imfjpz87h595ww4n1xf5r6b2gcx',
    url='https://rubygems.org/downloads/ffi-1.17.4-x86_64-linux-gnu.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Ruby FFI',
  home_page='https://github.com/ffi/ffi/wiki',
  license='BSD-3-Clause',
)
