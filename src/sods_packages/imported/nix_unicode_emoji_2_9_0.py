# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_unicode_version import nix_unicode_version
from sods_packages.imported.nix_ruby import nix_ruby

nix_unicode_emoji_2_9_0 = package(
  name='unicode-emoji-2.9.0',
  version='2.9.0',
  source=origin(
    name='unicode-emoji-2.9.0.gem',
    sha256='0fvm7z6s9nipbwsq4xqqz443g3x5lwkcpg7iwqxs9x43dd9r8h77',
    url='https://rubygems.org/downloads/unicode-emoji-2.9.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_unicode_version,
  ),
  impure_host_toolchain=True,
  synopsis='Unicode emoji data',
  home_page='https://github.com/janlelis/unicode-emoji',
  license='MIT',
)
