# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_public_suffix import nix_public_suffix
from sods_packages.imported.nix_ruby import nix_ruby

nix_addressable = package(
  name='addressable',
  version='2.9.0',
  source=origin(
    name='addressable-2.9.0.gem',
    sha256='1by7h2lwziiblizpd5yx87jsq8ppdhzvwf08ga34wzqgcv1nmpvz',
    url='https://rubygems.org/downloads/addressable-2.9.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_public_suffix,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='A replacement for URI::Generic',
  home_page='https://github.com/sporkmonger/addressable',
  license='Apache-2.0',
)
