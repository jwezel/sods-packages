# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_domain_name_ruby import nix_domain_name_ruby
from sods_packages.imported.nix_ruby import nix_ruby

nix_http_cookie = package(
  name='http-cookie',
  version='1.0.7',
  source=origin(
    name='http-cookie-1.0.7.gem',
    sha256='0lr2yk5g5vvf9nzlmkn3p7mhh9mn55gpdc7kl2w21xs46fgkjynb',
    url='https://rubygems.org/downloads/http-cookie-1.0.7.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_domain_name_ruby,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Ruby library to handle HTTP Cookies based on RFC 6265',
  home_page='https://github.com/sparklemotion/http-cookie',
  license='MIT',
)
