# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_mutex_m import nix_mutex_m
from sods_packages.imported.nix_ruby import nix_ruby

nix_httpclient = package(
  name='httpclient',
  version='2.9.0',
  source=origin(
    name='httpclient-2.9.0.gem',
    sha256='1j4qwj1nv66v3n9s4xqf64x2galvjm630bwa5xngicllwic5jr2b',
    url='https://rubygems.org/downloads/httpclient-2.9.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_mutex_m,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='gives something like the functionality of libwww-perl (LWP) in Ruby',
  home_page='https://github.com/nahi/httpclient',
  license='ruby',
)
