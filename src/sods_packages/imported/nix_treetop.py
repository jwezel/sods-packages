# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_polyglot import nix_polyglot
from sods_packages.imported.nix_ruby import nix_ruby

nix_treetop = package(
  name='treetop',
  version='1.6.9',
  source=origin(
    name='treetop-1.6.9.gem',
    sha256='0sdkd1v2h8dhj9ncsnpywmqv7w1mdwsyc5jwyxlxwriacv8qz8bd',
    url='https://rubygems.org/downloads/treetop-1.6.9.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_polyglot,
  ),
  impure_host_toolchain=True,
  synopsis='A Ruby-based parsing DSL based on parsing expression grammars',
  home_page='https://rubygems.org/gems/treetop',
  license='MIT',
)
