# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_rake_13_4_2 import nix_rake_13_4_2
from sods_packages.imported.nix_ruby import nix_ruby

nix_digest_crc = package(
  name='digest-crc',
  version='0.7.0',
  source=origin(
    name='digest-crc-0.7.0.gem',
    sha256='01wcsyhaadss4zzvqh12kvbq3hmkl5y4fck7pr608hd24qxc5bb4',
    url='https://rubygems.org/downloads/digest-crc-0.7.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_rake_13_4_2,
  ),
  impure_host_toolchain=True,
  synopsis='A Cyclic Redundancy Check (CRC) library for Ruby.',
  home_page='https://github.com/postmodern/digest-crc#readme',
  license='MIT',
)
