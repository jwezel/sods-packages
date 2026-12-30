# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_bigdecimal import nix_bigdecimal
from sods_packages.imported.nix_ffi import nix_ffi
from sods_packages.imported.nix_ruby import nix_ruby

nix_get_process_mem = package(
  name='get_process_mem',
  version='1.0.0',
  source=origin(
    name='get_process_mem-1.0.0.gem',
    sha256='1amlw0v8mal01k0c8n6i5x7a8fxw44myqm81dr6nlxxzpkrj8h6m',
    url='https://rubygems.org/downloads/get_process_mem-1.0.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_bigdecimal,
    nix_ffi,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Get memory usage of a process in Ruby',
  home_page='https://github.com/zombocom/get_process_mem',
  license='MIT',
)
