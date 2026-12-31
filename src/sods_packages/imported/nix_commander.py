# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_highline import nix_highline
from sods_packages.imported.nix_ruby import nix_ruby

nix_commander = package(
  name='commander',
  version='4.6.0',
  source=origin(
    name='commander-4.6.0.gem',
    sha256='1n8k547hqq9hvbyqbx2qi08g0bky20bbjca1df8cqq5frhzxq7bx',
    url='https://rubygems.org/downloads/commander-4.6.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_highline,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='The complete solution for Ruby command-line executables. Commander bridges the gap between other terminal related libraries you know and love (OptionParser, HighLine), while providing many new features, and an elegant API.',
  home_page='https://github.com/commander-rb/commander',
  license='MIT',
)
