# Manually packaged from the upstream RubyGems precompiled release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_ruby_sqlite3 = package(
  name='ruby-sqlite3',
  version='2.12.0',
  source=origin(
    name='sqlite3-2.12.0-x86_64-linux-gnu.gem',
    sha256='0nsi21al58v78brqkg09d15q1a8kq3x8666gbv08mjb6g0c2iiwm',
    url='https://rubygems.org/downloads/sqlite3-2.12.0-x86_64-linux-gnu.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Ruby library to interface with the SQLite3 database engine',
  home_page='https://github.com/sparklemotion/sqlite3-ruby',
  license='BSD-3-Clause',
)
