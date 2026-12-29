# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_kramdown import nix_kramdown
from sods_packages.imported.nix_ruby import nix_ruby

nix_kramdown_parser_gfm = package(
  name='kramdown-parser-gfm',
  version='1.1.0',
  source=origin(
    name='kramdown-parser-gfm-1.1.0.gem',
    sha256='0a8pb3v951f4x7h968rqfsa19c8arz21zw1vaj42jza22rap8fgv',
    url='https://rubygems.org/downloads/kramdown-parser-gfm-1.1.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby, nix_kramdown),
  impure_host_toolchain=True,
  synopsis='A kramdown parser for the GFM dialect of Markdown',
  home_page='https://github.com/kramdown/parser-gfm',
  license='MIT',
)
