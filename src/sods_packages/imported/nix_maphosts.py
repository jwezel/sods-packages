# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Shell
from sods_packages.imported.nix_colorize import nix_colorize
from sods_packages.imported.nix_hosts import nix_hosts
from sods_packages.imported.nix_linebreak import nix_linebreak
from sods_packages.imported.nix_ruby import nix_ruby

_FIX_RUBY_EXIST = Shell(
  Text(
    "sed -i 's/File\\.exists?/File.exist?/' "
    '"$out/libexec/maphosts"'
  )
)

nix_maphosts = package(
  name='maphosts',
  version='1.1.1',
  source=origin(
    name='maphosts-1.1.1.gem',
    sha256='0bb7wa4vr3lkaywh4hvl74j2w5n52870zh4ypwl9cr43fdrj4nkw',
    url='https://rubygems.org/downloads/maphosts-1.1.1.gem',
  ),
  build_system=ruby_gem_build_system,
  phases=ruby_gem_build_system.phases.after(
    'install', Phase('fix-ruby-exist', (_FIX_RUBY_EXIST,))
  ),
  native_inputs=(
    nix_ruby,
    nix_colorize,
    nix_hosts,
    nix_linebreak,
  ),
  impure_host_toolchain=True,
  synopsis='Keeps your project hostnames in sync with /etc/hosts',
  home_page='https://github.com/mpscholten/maphosts',
  license='MIT',
)
