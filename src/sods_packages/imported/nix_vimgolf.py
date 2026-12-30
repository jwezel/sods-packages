# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_abbrev import nix_abbrev
from sods_packages.imported.nix_highline import nix_highline
from sods_packages.imported.nix_json_pure import nix_json_pure
from sods_packages.imported.nix_libyaml import nix_libyaml
from sods_packages.imported.nix_ruby import nix_ruby
from sods_packages.imported.nix_thor import nix_thor

nix_vimgolf = package(
  name='vimgolf',
  version='0.5.0',
  source=origin(
    name='vimgolf-0.5.0.gem',
    sha256='190dzqkvshd4i6jf30xnpm4sczraw6rdh4wvfh6qnmg0czmj0sny',
    url='https://rubygems.org/downloads/vimgolf-0.5.0.gem',
  ),
  build_system=ruby_gem_build_system,
  inputs=(
    nix_abbrev,
    nix_highline,
    nix_json_pure,
    nix_libyaml,
    nix_thor,
  ),
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Game that tests Vim efficiency',
  home_page='https://vimgolf.com',
  license='MIT',
)
