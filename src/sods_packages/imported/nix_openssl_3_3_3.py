# Manually packaged from the upstream RubyGems release, building its C extension.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import zlib
from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Shell
from sods_packages.imported.nix_openssl import nix_openssl
from sods_packages.imported.nix_ruby import nix_ruby

_BUILD_EXTENSION = Shell(
  Text('''ruby=$(printf '%s\n' "${SODS_INPUTS:-}" |
  sed -n 's/^ruby=//p' | head -n 1)
openssl=$(printf '%s\n' "${SODS_INPUTS:-}" |
  sed -n 's/^openssl=//p' | head -n 1)
zlib=$(printf '%s\n' "${SODS_INPUTS:-}" |
  sed -n 's/^zlib=//p' | head -n 1)
cd ext/openssl
"$ruby/bin/ruby" extconf.rb \
  --with-openssl-dir="$openssl" \
  --with-opt-dir="$zlib"
make -j"${SODS_JOBS:-1}"
mkdir -p "$out/lib/ruby/site_ruby"
cp openssl.so "$out/lib/ruby/site_ruby/openssl.so"''')
)

nix_openssl_3_3_3 = package(
  name='openssl-3.3.3',
  version='3.3.3',
  source=origin(
    name='openssl-3.3.3.gem',
    sha256='0dfkwb2n4l7wrcal4f8niadvphhi181jdf7s48qw31r9iw9h4sfl',
    url='https://rubygems.org/downloads/openssl-3.3.3.gem',
  ),
  build_system=ruby_gem_build_system,
  phases=ruby_gem_build_system.phases.after(
    'install', Phase('build-extension', (_BUILD_EXTENSION,))
  ),
  native_inputs=(
    nix_ruby,
    nix_openssl,
    zlib,
  ),
  impure_host_toolchain=True,
  synopsis='SSL/TLS and general-purpose cryptography for Ruby',
  home_page='https://github.com/ruby/openssl',
  license='BSD-2-Clause',
)
