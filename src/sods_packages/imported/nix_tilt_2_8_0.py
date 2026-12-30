# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_tilt_2_8_0 = package(
  name='tilt-2.8.0',
  version='2.8.0',
  source=origin(
    name='tilt-2.8.0.gem',
    sha256='089pvsdyf8krrhzavqm1lq4yqf79valiklnn290y1qbgf6r2wixs',
    url='https://rubygems.org/downloads/tilt-2.8.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Generic interface to multiple Ruby template engines',
  home_page='https://github.com/jeremyevans/tilt',
  license='MIT',
)
