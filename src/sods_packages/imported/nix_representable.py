# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_declarative import nix_declarative
from sods_packages.imported.nix_ruby import nix_ruby
from sods_packages.imported.nix_trailblazer_option import nix_trailblazer_option
from sods_packages.imported.nix_uber import nix_uber

nix_representable = package(
  name='representable',
  version='3.2.0',
  source=origin(
    name='representable-3.2.0.gem',
    sha256='1kms3r6w6pnryysnaqqa9fsn0v73zx1ilds9d1c565n3xdzbyafc',
    url='https://rubygems.org/downloads/representable-3.2.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_declarative,
    nix_ruby,
    nix_trailblazer_option,
    nix_uber,
  ),
  impure_host_toolchain=True,
  synopsis='Renders and parses JSON/XML/YAML documents from and to Ruby objects. Includes plain properties, collections, nesting, coercion and more.',
  home_page='https://github.com/trailblazer/representable/',
  license='MIT',
)
