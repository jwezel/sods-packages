# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_tty_cursor = package(
  name='tty-cursor',
  version='0.7.1',
  source=origin(
    name='tty-cursor-0.7.1.gem',
    sha256='0j5zw041jgkmn605ya1zc151bxgxl6v192v2i26qhxx7ws2l2lvr',
    url='https://rubygems.org/downloads/tty-cursor-0.7.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='The purpose of this library is to help move the terminal cursor around and manipulate text by using intuitive method calls.',
  home_page='https://ttytoolkit.org',
  license='MIT',
)
