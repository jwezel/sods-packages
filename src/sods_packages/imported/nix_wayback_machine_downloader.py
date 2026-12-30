# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Shell
from sods_packages.imported.nix_ruby import nix_ruby

# The gem executable loads its library with a path relative to the gem root;
# the SODS install layout moves executables to ``libexec`` and the library to
# ``site_ruby``, so load it through ``RUBYLIB`` instead.
_FIX_REQUIRE_RELATIVE = Shell(
  Text(
    "sed -i \"s|require_relative '../lib/wayback_machine_downloader'|"
    "require 'wayback_machine_downloader'|\" "
    '"$out/libexec/wayback_machine_downloader"'
  )
)

nix_wayback_machine_downloader = package(
  name='wayback_machine_downloader',
  version='2.3.1',
  source=origin(
    name='wayback_machine_downloader-2.3.1.gem',
    sha256='170426sashqc2k2angg8d0bhs7spi1x1isv6cyk2hif0l6xxm3cm',
    url='https://rubygems.org/downloads/wayback_machine_downloader-2.3.1.gem',
  ),
  build_system=ruby_gem_build_system,
  phases=ruby_gem_build_system.phases.after(
    'install', Phase('fix-require-relative', (_FIX_REQUIRE_RELATIVE,))
  ),
  native_inputs=(
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Download websites from the Internet Archive Wayback Machine',
  home_page='https://github.com/hartator/wayback-machine-downloader',
  license='MIT',
)
