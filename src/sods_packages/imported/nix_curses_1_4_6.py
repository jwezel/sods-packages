# Manually packaged from the upstream RubyGems release, building its C extension.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import ncurses, zlib
from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Shell
from sods_packages.imported.nix_ruby import nix_ruby

_BUILD_EXTENSION = Shell(
  Text('''ruby=$(printf '%s\n' "${SODS_INPUTS:-}" |
  sed -n 's/^ruby=//p' | head -n 1)
ncurses=$(printf '%s\n' "${SODS_INPUTS:-}" |
  sed -n 's/^ncurses=//p' | head -n 1)
zlib=$(printf '%s\n' "${SODS_INPUTS:-}" |
  sed -n 's/^zlib=//p' | head -n 1)
cd ext/curses
"$ruby/bin/ruby" extconf.rb \
  --with-ncurses-dir="$ncurses" \
  --with-opt-dir="$zlib"
make -j"${SODS_JOBS:-1}"
mkdir -p "$out/lib/ruby/site_ruby"
cp curses.so "$out/lib/ruby/site_ruby/curses.so"''')
)

nix_curses_1_4_6 = package(
  name='curses-1.4.6',
  version='1.4.6',
  source=origin(
    name='curses-1.4.6.gem',
    sha256='15pj04v9m06lj7xcq5xjk6b0nqfpq3kiaisjmh2pysmi6nvsg9ly',
    url='https://rubygems.org/downloads/curses-1.4.6.gem',
  ),
  build_system=ruby_gem_build_system,
  phases=ruby_gem_build_system.phases.after(
    'install', Phase('build-extension', (_BUILD_EXTENSION,))
  ),
  native_inputs=(
    nix_ruby,
    ncurses,
    zlib,
  ),
  impure_host_toolchain=True,
  synopsis='A Ruby binding for curses, ncurses, and PDCurses',
  home_page='https://github.com/ruby/curses',
  license='BSD-2-Clause',
)
