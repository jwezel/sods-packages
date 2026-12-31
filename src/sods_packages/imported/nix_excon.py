# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_excon = package(
  name='excon',
  version='0.112.0',
  source=origin(
    name='excon-0.112.0.gem',
    sha256='1w7098hnyby5sn2315qy26as6kxlxivxlcrs714amj9g9hxaryfs',
    url='https://rubygems.org/downloads/excon-0.112.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='EXtended http(s) CONnections',
  home_page='https://github.com/excon/excon',
  license='MIT',
)
