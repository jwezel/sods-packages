# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_addressable import nix_addressable
from sods_packages.imported.nix_googleauth import nix_googleauth
from sods_packages.imported.nix_httpclient import nix_httpclient
from sods_packages.imported.nix_mini_mime import nix_mini_mime
from sods_packages.imported.nix_representable import nix_representable
from sods_packages.imported.nix_retriable import nix_retriable
from sods_packages.imported.nix_rexml import nix_rexml
from sods_packages.imported.nix_ruby import nix_ruby

nix_google_apis_core = package(
  name='google-apis-core',
  version='0.11.3',
  source=origin(
    name='google-apis-core-0.11.3.gem',
    sha256='15ycm7al9dizabbqmri5xmiz8mbcci343ygb64ndbmr9n49p08a3',
    url='https://rubygems.org/downloads/google-apis-core-0.11.3.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_addressable,
    nix_googleauth,
    nix_httpclient,
    nix_mini_mime,
    nix_representable,
    nix_retriable,
    nix_rexml,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Common utility and base classes for legacy Google REST clients',
  home_page='https://github.com/google/google-api-ruby-client',
  license='Apache-2.0',
)
