# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_faraday_httpclient = package(
  name='faraday-httpclient',
  version='1.0.1',
  source=origin(
    name='faraday-httpclient-1.0.1.gem',
    sha256='0fyk0jd3ks7fdn8nv3spnwjpzx2lmxmg2gh4inz3by1zjzqg33sc',
    url='https://rubygems.org/downloads/faraday-httpclient-1.0.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Faraday adapter for HTTPClient',
  home_page='https://github.com/lostisland/faraday-httpclient',
  license='MIT',
)
