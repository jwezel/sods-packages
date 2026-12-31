# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_base64_0_3_0 import nix_base64_0_3_0
from sods_packages.imported.nix_ruby import nix_ruby

nix_jwt_2_10_1 = package(
  name='jwt-2.10.1',
  version='2.10.1',
  source=origin(
    name='jwt-2.10.1.gem',
    sha256='1i8wmzgb5nfhvkx1f6bhdwfm7v772172imh439v3xxhkv3hllhp6',
    url='https://rubygems.org/downloads/jwt-2.10.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_base64_0_3_0,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='A pure ruby implementation of the RFC 7519 OAuth JSON Web Token (JWT) standard.',
  home_page='https://github.com/jwt/ruby-jwt',
  license='MIT',
)
