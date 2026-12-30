# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_yajl_ruby = package(
  name='yajl-ruby',
  version='1.4.3',
  source=origin(
    name='yajl-ruby-1.4.3.gem',
    sha256='1lni4jbyrlph7sz8y49q84pb0sbj82lgwvnjnsiv01xf26f4v5wc',
    url='https://rubygems.org/downloads/yajl-ruby-1.4.3.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Ruby C bindings to the YAJL JSON parser',
  home_page='https://github.com/brianmario/yajl-ruby',
  license='MIT',
)
