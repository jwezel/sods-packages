# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_rouge = package(
  name='rouge',
  version='3.28.0',
  source=origin(
    name='rouge-3.28.0.gem',
    sha256='080fswzii68wnbsg7pgq55ba7p289sqjlxwp4vch0h32qy1f8v8d',
    url='https://rubygems.org/downloads/rouge-3.28.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Rouge aims to a be a simple, easy-to-extend drop-in replacement for pygments.',
  home_page='http://rouge.jneen.net/',
  license='MIT OR BSD-2-Clause',
)
