# Manually adjusted to build the Ruby interpreter without YJIT/Rust or optional C extensions.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import zlib
from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_libyaml import nix_libyaml

nix_ruby = package(
  name='ruby',
  version='3.4.13',
  source=origin(
    name='ruby-3.4.13.tar.gz',
    sha256='06imgwbyygqxx7dwpbxmhx7wzjxjy6h1dn7cnz1s6962v0yvzlyh',
    url='https://cache.ruby-lang.org/pub/ruby/3.4/ruby-3.4.13.tar.gz',
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check'),
  configure_flags=(
    Text('--disable-install-doc'),
    Text('--disable-yjit'),
    Text('--without-gmp'),
    Text('--with-out-ext=openssl,fiddle'),
  ),
  inputs=(zlib, nix_libyaml),
  impure_host_toolchain=True,
  synopsis='Object-oriented language for quick and easy programming',
  home_page='https://www.ruby-lang.org/',
  license='Ruby',
)
