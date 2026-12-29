# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_mustache_ruby = package(
  name='mustache-ruby',
  version='1.1.1',
  source=origin(
    name='mustache-1.1.1.gem',
    sha256='1l0p4wx15mi3wnamfv92ipkia4nsx8qi132c6g51jfdma3fiz2ch',
    url='https://rubygems.org/downloads/mustache-1.1.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='A framework-agnostic way to render logic-free views',
  home_page='https://github.com/mustache/mustache',
  license='MIT',
)
