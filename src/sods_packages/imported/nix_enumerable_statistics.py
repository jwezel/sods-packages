# Manually packaged from the upstream RubyGems release, building its C extension.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import zlib
from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Shell
from sods_packages.imported.nix_ruby import nix_ruby

_BUILD_EXTENSION = Shell(
  Text('''ruby=$(printf '%s\\n' "${SODS_INPUTS:-}" |
  sed -n 's/^ruby=//p' | head -n 1)
zlib=$(printf '%s\\n' "${SODS_INPUTS:-}" |
  sed -n 's/^zlib=//p' | head -n 1)
cd ext/enumerable/statistics/extension
"$ruby/bin/ruby" extconf.rb --with-opt-dir="$zlib"
make -j"${SODS_JOBS:-1}"
mkdir -p "$out/lib/ruby/site_ruby/enumerable/statistics"
cp extension.so "$out/lib/ruby/site_ruby/enumerable/statistics/extension.so"''')
)

nix_enumerable_statistics = package(
  name='enumerable-statistics',
  version='2.0.8',
  source=origin(
    name='enumerable-statistics-2.0.8.gem',
    sha256='1cqksgv0cf69cd30kxk2r0lq1y784wn5nvlyabfqilf1vvy6j38y',
    url='https://rubygems.org/downloads/enumerable-statistics-2.0.8.gem',
  ),
  build_system=ruby_gem_build_system,
  phases=ruby_gem_build_system.phases.after(
    'install', Phase('build-extension', (_BUILD_EXTENSION,))
  ),
  native_inputs=(
    nix_ruby,
    zlib,
  ),
  impure_host_toolchain=True,
  synopsis='Statistics features for Enumerable',
  home_page='https://github.com/mrkn/enumerable-statistics',
  license='MIT',
)
