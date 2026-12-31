# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_faraday_em_http = package(
  name='faraday-em_http',
  version='1.0.0',
  source=origin(
    name='faraday-em_http-1.0.0.gem',
    sha256='12cnqpbak4vhikrh2cdn94assh3yxza8rq2p9w2j34bqg5q4qgbs',
    url='https://rubygems.org/downloads/faraday-em_http-1.0.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Faraday adapter for Em::Http',
  home_page='https://github.com/lostisland/faraday-em_http',
  license='MIT',
)
