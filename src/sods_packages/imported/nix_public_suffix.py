# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_public_suffix = package(
  name='public_suffix',
  version='7.0.5',
  source=origin(
    name='public_suffix-7.0.5.gem',
    sha256='08znfv30pxmdkjyihvbjqbvv874dj3nybmmyscl958dy3f7v12qs',
    url='https://rubygems.org/downloads/public_suffix-7.0.5.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='A Ruby domain name parser based on the Public Suffix List',
  home_page='https://github.com/weppos/publicsuffix-ruby',
  license='MIT',
)
