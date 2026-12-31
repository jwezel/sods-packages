# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_addressable import nix_addressable
from sods_packages.imported.nix_faraday_1_10_4 import nix_faraday_1_10_4
from sods_packages.imported.nix_jwt_2_10_1 import nix_jwt_2_10_1
from sods_packages.imported.nix_multi_json import nix_multi_json
from sods_packages.imported.nix_ruby import nix_ruby

nix_signet = package(
  name='signet',
  version='0.20.0',
  source=origin(
    name='signet-0.20.0.gem',
    sha256='18s7xiclzajp9w9cmq8k28iy5ig1zpx1zv1mrm416cb2c0m0wrmw',
    url='https://rubygems.org/downloads/signet-0.20.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_addressable,
    nix_faraday_1_10_4,
    nix_jwt_2_10_1,
    nix_multi_json,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Signet is an OAuth 1.0 / OAuth 2.0 implementation.',
  home_page='https://github.com/googleapis/signet',
  license='Apache-2.0',
)
