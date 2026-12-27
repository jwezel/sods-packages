# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_polyglot = package(
  name='polyglot',
  version='0.3.5',
  source=origin(
    name='polyglot-0.3.5.gem',
    sha256='1bqnxwyip623d8pr29rg6m8r0hdg08fpr2yb74f46rn1wgsnxmjr',
    url='https://rubygems.org/downloads/polyglot-0.3.5.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Augment the Ruby require mechanism to load other file types',
  home_page='https://rubygems.org/gems/polyglot',
  license='MIT',
)
