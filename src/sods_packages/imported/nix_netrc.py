# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_netrc = package(
  name='netrc',
  version='0.11.0',
  source=origin(
    name='netrc-0.11.0.gem',
    sha256='0gzfmcywp1da8nzfqsql2zqi648mfnx6qwkig3cv36n9m0yy676y',
    url='https://rubygems.org/downloads/netrc-0.11.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Read and update netrc files',
  home_page='https://github.com/geemus/netrc',
  license='MIT',
)
