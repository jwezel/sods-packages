# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_faraday_1_10_4 import nix_faraday_1_10_4
from sods_packages.imported.nix_jwt_2_10_1 import nix_jwt_2_10_1
from sods_packages.imported.nix_multi_json import nix_multi_json
from sods_packages.imported.nix_os import nix_os
from sods_packages.imported.nix_ruby import nix_ruby
from sods_packages.imported.nix_signet import nix_signet

nix_googleauth = package(
  name='googleauth',
  version='1.8.1',
  source=origin(
    name='googleauth-1.8.1.gem',
    sha256='1ry9v23kndgx2pxq9v31l68k9lnnrcz1w4v75bkxq88jmbddljl1',
    url='https://rubygems.org/downloads/googleauth-1.8.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_faraday_1_10_4,
    nix_jwt_2_10_1,
    nix_multi_json,
    nix_os,
    nix_ruby,
    nix_signet,
  ),
  impure_host_toolchain=True,
  synopsis='Implements simple authorization for accessing Google APIs, and provides support for Application Default Credentials.',
  home_page='https://github.com/googleapis/google-auth-library-ruby',
  license='Apache-2.0',
)
