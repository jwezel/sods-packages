# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_kramdown import nix_kramdown
from sods_packages.imported.nix_kramdown_parser_gfm import (
  nix_kramdown_parser_gfm,
)
from sods_packages.imported.nix_libyaml import nix_libyaml
from sods_packages.imported.nix_mustache_ruby import nix_mustache_ruby
from sods_packages.imported.nix_nokogiri import nix_nokogiri
from sods_packages.imported.nix_ruby import nix_ruby

nix_ronn = package(
  name='ronn',
  version='0.10.1',
  source=origin(
    name='ronn-ng-0.10.1.gem',
    sha256='1h2y2v3wkl5c710wfanqwxlxi74l1ssva8yrzsg8iypvq22h3ssf',
    url='https://rubygems.org/downloads/ronn-ng-0.10.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_libyaml,
    nix_kramdown,
    nix_kramdown_parser_gfm,
    nix_mustache_ruby,
    nix_nokogiri,
  ),
  impure_host_toolchain=True,
  synopsis='Markdown-based tool for building manpages',
  home_page='https://github.com/apjanke/ronn-ng',
  license='MIT',
)
