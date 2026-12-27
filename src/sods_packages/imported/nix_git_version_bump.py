# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_git_version_bump = package(
  name='git-version-bump',
  version='0.15.1',
  source=origin(
    name='git-version-bump-0.15.1.gem',
    sha256='0xcj20gmbpqn2gcpid4pxpnimfdg2ip9jnl1572naz0magcrwl2s',
    url='https://rubygems.org/downloads/git-version-bump-0.15.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Get the version of a git checkout or gem',
  home_page='https://rubygems.org/gems/git-version-bump',
  license='MIT',
)
