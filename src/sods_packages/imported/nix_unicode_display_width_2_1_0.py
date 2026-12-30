# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_unicode_display_width_2_1_0 = package(
  name='unicode-display_width-2.1.0',
  version='2.1.0',
  source=origin(
    name='unicode-display_width-2.1.0.gem',
    sha256='0csjm9shhfik0ci9mgimb7hf3xgh7nx45rkd9rzgdz6vkwr8rzxn',
    url='https://rubygems.org/downloads/unicode-display_width-2.1.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Monospace Unicode character width in Ruby',
  home_page='https://github.com/janlelis/unicode-display_width',
  license='MIT',
)
