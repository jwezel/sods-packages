# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_characteristics import nix_characteristics
from sods_packages.imported.nix_paint_2_2_1 import nix_paint_2_2_1
from sods_packages.imported.nix_rationalist import nix_rationalist
from sods_packages.imported.nix_ruby import nix_ruby
from sods_packages.imported.nix_symbolify import nix_symbolify
from sods_packages.imported.nix_unicode_categories import nix_unicode_categories
from sods_packages.imported.nix_unicode_display_width_2_1_0 import (
  nix_unicode_display_width_2_1_0,
)
from sods_packages.imported.nix_unicode_emoji_2_9_0 import nix_unicode_emoji_2_9_0
from sods_packages.imported.nix_unicode_name import nix_unicode_name
from sods_packages.imported.nix_unicode_sequence_name import (
  nix_unicode_sequence_name,
)
from sods_packages.imported.nix_unicode_types import nix_unicode_types
from sods_packages.imported.nix_unicode_version import nix_unicode_version

nix_uniscribe = package(
  name='uniscribe',
  version='1.7.0',
  source=origin(
    name='uniscribe-1.7.0.gem',
    sha256='0k66h24waqy51yfqkb1iish0kc3ky85h51dikzdhk6i51q2vrx7i',
    url='https://rubygems.org/downloads/uniscribe-1.7.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_characteristics,
    nix_paint_2_2_1,
    nix_rationalist,
    nix_symbolify,
    nix_unicode_categories,
    nix_unicode_display_width_2_1_0,
    nix_unicode_emoji_2_9_0,
    nix_unicode_name,
    nix_unicode_sequence_name,
    nix_unicode_types,
    nix_unicode_version,
  ),
  impure_host_toolchain=True,
  synopsis='Explains Unicode characters/code points: Displays their name, category, and shows compositions',
  home_page='https://github.com/janlelis/uniscribe',
  license='MIT',
)
