# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_domain_name_ruby = package(
  name='domain_name',
  version='0.6.20240107',
  source=origin(
    name='domain_name-0.6.20240107.gem',
    sha256='0cyr2xm576gqhqicsyqnhanni47408w2pgvrfi8pd13h2li3nsaz',
    url='https://rubygems.org/downloads/domain_name-0.6.20240107.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Domain Name manipulation library for Ruby',
  home_page='https://github.com/knu/ruby-domain_name',
  license='BSD-2-Clause',
)
