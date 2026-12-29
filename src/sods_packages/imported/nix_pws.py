# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_clipboard import nix_clipboard
from sods_packages.imported.nix_paint import nix_paint
from sods_packages.imported.nix_pbkdf2_ruby import nix_pbkdf2_ruby
from sods_packages.imported.nix_ruby import nix_ruby

nix_pws = package(
  name='pws',
  version='1.0.6',
  source=origin(
    name='pws-1.0.6.gem',
    sha256='1brn123mmrw09ji60sa13ylgfjjp7aicz07hm9h0dc3162zlw5wn',
    url='https://rubygems.org/downloads/pws-1.0.6.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_clipboard,
    nix_paint,
    nix_pbkdf2_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Command-line password safe',
  home_page='https://github.com/janlelis/pws',
  license='MIT',
)
