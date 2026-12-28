# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_ansi = package(
  name='ansi',
  version='1.5.0',
  source=origin(
    name='ansi-1.5.0.gem',
    sha256='14ims9zfal4gs2wpx2m5rd8zsrl2k794d359shkrsgg3fhr2a22l',
    url='https://rubygems.org/downloads/ansi-1.5.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='ANSI at your fingertips!',
  home_page='http://rubyworks.github.com/ansi',
  license='BSD-2-Clause',
)
