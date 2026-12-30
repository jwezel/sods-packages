# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_watson_ruby = package(
  name='watson-ruby',
  version='1.6.3',
  source=origin(
    name='watson-ruby-1.6.3.gem',
    sha256='1d5m29nr0i030q8ygmbapwri5ndcg2q6lf8a15bk79lfcp9xyj9w',
    url='https://rubygems.org/downloads/watson-ruby-1.6.3.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Inline issue manager',
  home_page='https://goosecode.com/watson/',
  license='MIT',
)
