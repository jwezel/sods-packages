# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_http_accept = package(
  name='http-accept',
  version='1.7.0',
  source=origin(
    name='http-accept-1.7.0.gem',
    sha256='09m1facypsdjynfwrcv19xcb1mqg8z6kk31g8r33pfxzh838c9n6',
    url='https://rubygems.org/downloads/http-accept-1.7.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Parse Accept and Accept-Language HTTP headers',
  home_page='https://github.com/ioquatix/http-accept',
  license='MIT',
)
