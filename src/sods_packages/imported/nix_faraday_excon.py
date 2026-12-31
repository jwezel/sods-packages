# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_faraday_excon = package(
  name='faraday-excon',
  version='1.1.0',
  source=origin(
    name='faraday-excon-1.1.0.gem',
    sha256='0h09wkb0k0bhm6dqsd47ac601qiaah8qdzjh8gvxfd376x1chmdh',
    url='https://rubygems.org/downloads/faraday-excon-1.1.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Faraday adapter for Excon',
  home_page='https://github.com/excon/faraday-excon',
  license='MIT',
)
