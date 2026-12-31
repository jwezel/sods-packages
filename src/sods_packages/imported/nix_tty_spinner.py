# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby
from sods_packages.imported.nix_tty_cursor import nix_tty_cursor

nix_tty_spinner = package(
  name='tty-spinner',
  version='0.9.3',
  source=origin(
    name='tty-spinner-0.9.3.gem',
    sha256='0hh5awmijnzw9flmh5ak610x1d00xiqagxa5mbr63ysggc26y0qf',
    url='https://rubygems.org/downloads/tty-spinner-0.9.3.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_tty_cursor,
  ),
  impure_host_toolchain=True,
  synopsis='A terminal spinner for tasks that have non-deterministic time frame.',
  home_page='https://ttytoolkit.org',
  license='MIT',
)
