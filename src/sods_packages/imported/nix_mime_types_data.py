# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_mime_types_data = package(
  name='mime-types-data',
  version='3.2024.0903',
  source=origin(
    name='mime-types-data-3.2024.0903.gem',
    sha256='0d5bmxcq87nj6h5rx6b1fkdzq8256yba97s2vlkszpwhc47m9rfs',
    url='https://rubygems.org/downloads/mime-types-data-3.2024.0903.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Registry for information about MIME media type definitions',
  home_page='https://github.com/mime-types/mime-types-data/',
  license='MIT',
)
