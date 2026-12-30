# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_mustermann = package(
  name='mustermann',
  version='3.1.1',
  source=origin(
    name='mustermann-3.1.1.gem',
    sha256='163i29mdcr1h0nximk3d51a1fgp7vz3sfasn8p1rjm2d4g3p0qac',
    url='https://rubygems.org/downloads/mustermann-3.1.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Your personal string matching expert.',
  home_page='https://github.com/sinatra/mustermann',
  license='MIT',
)
