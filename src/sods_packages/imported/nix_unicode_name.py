# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_unicode_types import nix_unicode_types
from sods_packages.imported.nix_ruby import nix_ruby

nix_unicode_name = package(
  name='unicode-name',
  version='1.10.0',
  source=origin(
    name='unicode-name-1.10.0.gem',
    sha256='18ly2yy1jbdcvxgfyn2n17c2v54n9llzvr7klbfhy285lz1ylkdd',
    url='https://rubygems.org/downloads/unicode-name-1.10.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_unicode_types,
  ),
  impure_host_toolchain=True,
  synopsis='Unicode character names',
  home_page='https://github.com/janlelis/unicode-name',
  license='MIT',
)
