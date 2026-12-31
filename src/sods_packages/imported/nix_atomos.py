# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_atomos = package(
  name='atomos',
  version='0.1.3',
  source=origin(
    name='atomos-0.1.3.gem',
    sha256='17vq6sjyswr5jfzwdccw748kgph6bdw30bakwnn6p8sl4hpv4hvx',
    url='https://rubygems.org/downloads/atomos-0.1.3.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='A simple gem to atomically write files',
  home_page='https://github.com/segiddins/atomos',
  license='MIT',
)
