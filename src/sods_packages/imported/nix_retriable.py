# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_retriable = package(
  name='retriable',
  version='3.1.2',
  source=origin(
    name='retriable-3.1.2.gem',
    sha256='1q48hqws2dy1vws9schc0kmina40gy7sn5qsndpsfqdslh65snha',
    url='https://rubygems.org/downloads/retriable-3.1.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Retriable is a simple DSL to retry failed code blocks with randomized exponential backoff. This is especially useful when interacting with external APIs/services or file system calls.',
  home_page='https://github.com/kamui/retriable',
  license='MIT',
)
