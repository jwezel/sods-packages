# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_rack = package(
  name='rack',
  version='3.2.6',
  source=origin(
    name='rack-3.2.6.gem',
    sha256='1hhjy9gcp52dzij05gmidqac8g28ski5xm67prwmdqmjfcgqxmsy',
    url='https://rubygems.org/downloads/rack-3.2.6.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='A modular Ruby webserver interface.',
  home_page='https://github.com/rack/rack',
  license='MIT',
)
