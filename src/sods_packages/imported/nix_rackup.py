# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_rack import nix_rack
from sods_packages.imported.nix_ruby import nix_ruby

nix_rackup = package(
  name='rackup',
  version='2.3.1',
  source=origin(
    name='rackup-2.3.1.gem',
    sha256='0s48d2a0z5f0cg4npvzznf933vipi6j7gmk16yc913kpadkw4ybc',
    url='https://rubygems.org/downloads/rackup-2.3.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_rack,
  ),
  impure_host_toolchain=True,
  synopsis='A general server command for Rack applications.',
  home_page='https://github.com/rack/rackup',
  license='MIT',
)
