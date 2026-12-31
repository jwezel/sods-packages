# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_trailblazer_option = package(
  name='trailblazer-option',
  version='0.1.2',
  source=origin(
    name='trailblazer-option-0.1.2.gem',
    sha256='18s48fndi2kfvrfzmq6rxvjfwad347548yby0341ixz1lhpg3r10',
    url='https://rubygems.org/downloads/trailblazer-option-0.1.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Wrap an option at compile-time and `call` it at runtime, which allows to have the common `-> ()`, `:method` or `Callable` pattern used for most options.',
  home_page='https://trailblazer.to/',
  license='MIT',
)
