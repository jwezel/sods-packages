# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ffi import nix_ffi
from sods_packages.imported.nix_logger_1_7_0 import nix_logger_1_7_0
from sods_packages.imported.nix_ruby import nix_ruby

nix_ethon = package(
  name='ethon',
  version='0.18.0',
  source=origin(
    name='ethon-0.18.0.gem',
    sha256='1cpwds6mpija1bwh8p89fqa993llssvi81w5ic3cnj04yg4sz65m',
    url='https://rubygems.org/downloads/ethon-0.18.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ffi,
    nix_logger_1_7_0,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Libcurl wrapper for Ruby',
  home_page='https://github.com/typhoeus/ethon',
  license='MIT',
)
