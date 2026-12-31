# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_declarative = package(
  name='declarative',
  version='0.0.20',
  source=origin(
    name='declarative-0.0.20.gem',
    sha256='1yczgnqrbls7shrg63y88g7wand2yp9h6sf56c9bdcksn5nds8c0',
    url='https://rubygems.org/downloads/declarative-0.0.20.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='DSL for nested generic schemas with inheritance and refining.',
  home_page='https://github.com/apotonick/declarative',
  license='MIT',
)
