# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_mime_types_data import nix_mime_types_data
from sods_packages.imported.nix_ruby import nix_ruby

nix_mime_types_3_5_2 = package(
  name='mime-types-3.5.2',
  version='3.5.2',
  source=origin(
    name='mime-types-3.5.2.gem',
    sha256='1r64z0m5zrn4k37wabfnv43wa6yivgdfk6cf2rpmmirlz889yaf1',
    url='https://rubygems.org/downloads/mime-types-3.5.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_mime_types_data,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Library and registry for MIME content type definitions',
  home_page='https://github.com/mime-types/ruby-mime-types/',
  license='MIT',
)
