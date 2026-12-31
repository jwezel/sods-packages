# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby
from sods_packages.imported.nix_unicode_display_width_2_1_0 import nix_unicode_display_width_2_1_0

nix_terminal_table = package(
  name='terminal-table',
  version='3.0.2',
  source=origin(
    name='terminal-table-3.0.2.gem',
    sha256='14dfmfjppmng5hwj7c5ka6qdapawm3h6k9lhn8zj001ybypvclgr',
    url='https://rubygems.org/downloads/terminal-table-3.0.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_unicode_display_width_2_1_0,
  ),
  impure_host_toolchain=True,
  synopsis='Simple, feature rich ascii table generation library',
  home_page='https://github.com/tj/terminal-table',
  license='MIT',
)
