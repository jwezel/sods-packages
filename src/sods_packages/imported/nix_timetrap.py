# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Shell
from sods_packages.imported.nix_chronic import nix_chronic
from sods_packages.imported.nix_libyaml import nix_libyaml
from sods_packages.imported.nix_ruby import nix_ruby
from sods_packages.imported.nix_ruby_sqlite3 import nix_ruby_sqlite3
from sods_packages.imported.nix_sequel import nix_sequel

# The gem's bin scripts require the library through a path relative to
# ``bin/``, but the gem build system moves executables into ``libexec/`` and
# installs the library under ``lib/ruby/site_ruby``.  Resolve it by name via
# the wrapper's RUBYLIB instead.
_FIX_EXECUTABLES = Shell(
  Text(
    'sed -i '
    '-e "s#require File.expand_path(File.dirname(__FILE__) + \'/../lib/timetrap\')#require \'timetrap\'#" '
    '-e "s#require File.expand_path(File.join( File.dirname(__FILE__), \'..\', \'lib\', \'timetrap\'))#require \'timetrap\'#" '
    '"$out/libexec/t" "$out/libexec/timetrap" "$out/libexec/dev_t"'
  )
)

nix_timetrap = package(
  name='timetrap',
  version='1.15.5',
  source=origin(
    name='timetrap-1.15.5.gem',
    sha256='0gcs9vyg1i3nsiiwrkqza14qj7h3chlg6w5icbf0ggjzswz3rwd2',
    url='https://rubygems.org/downloads/timetrap-1.15.5.gem',
  ),
  build_system=ruby_gem_build_system,
  phases=ruby_gem_build_system.phases.after(
    'install', Phase('fix-executables', (_FIX_EXECUTABLES,))
  ),
  native_inputs=(
    nix_ruby,
    nix_chronic,
    nix_sequel,
    nix_ruby_sqlite3,
    nix_libyaml,
  ),
  impure_host_toolchain=True,
  synopsis='Command line time tracker',
  home_page='https://github.com/samg/timetrap',
  license='MIT',
)
