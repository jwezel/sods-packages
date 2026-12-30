# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_concurrent_ruby import nix_concurrent_ruby
from sods_packages.imported.nix_connection_pool import nix_connection_pool
from sods_packages.imported.nix_i18n import nix_i18n
from sods_packages.imported.nix_tzinfo import nix_tzinfo
from sods_packages.imported.nix_ruby import nix_ruby

nix_activesupport = package(
  name='activesupport',
  version='7.2.1',
  source=origin(
    name='activesupport-7.2.1.gem',
    sha256='094cv9kxa8hwlsw3c0njkvvayd0wszcz9b6xywv4yajrg83zlmvm',
    url='https://rubygems.org/downloads/activesupport-7.2.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_concurrent_ruby,
    nix_connection_pool,
    nix_i18n,
    nix_tzinfo,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='A toolkit of support libraries and Ruby core extensions extracted from Rails',
  home_page='https://rubyonrails.org',
  license='MIT',
)
