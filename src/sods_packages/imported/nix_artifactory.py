# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_artifactory = package(
  name='artifactory',
  version='3.0.17',
  source=origin(
    name='artifactory-3.0.17.gem',
    sha256='0qzj389l2a3zig040h882mf6cxfa71pm2nk51l4p85n3ck4xa8rh',
    url='https://rubygems.org/downloads/artifactory-3.0.17.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='A Ruby client for Artifactory',
  home_page='https://github.com/chef/artifactory-client',
  license='Apache-2.0',
)
