'''GeoLite Legacy IP geolocation databases (manual package).'''

from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import zstd
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

_INSTALL = Text('''set -eu
mkdir -p "$out/share/GeoIP"
work=$(mktemp -d)
extra=${SODS_SOURCES#geoip-database-extra=}
index=0
for archive in "$src" "$extra"; do
  index=$((index + 1))
  mkdir -p "$work/$index"
  zstd -dc "$archive" | tar xf - -C "$work/$index"
  cp "$work/$index"/usr/share/GeoIP/*.dat "$out/share/GeoIP/"
done
rm -rf "$work"
chmod -R u+w "$out"''')

nix_geolite_legacy = package(
  name='geolite-legacy',
  version='20260204',
  source=origin(
    name='geoip-database-20260204-1-any.pkg.tar.zst',
    sha256='02hgr7zr6f2b52qq9qsjkqkbnrpl8kwsxr2qdh5mpj26falrc703',
    url='https://archive.archlinux.org/packages/g/geoip-database/geoip-database-20260204-1-any.pkg.tar.zst',
  ),
  sources=(
    origin(
      name='geoip-database-extra',
      sha256='025fpvmxkcc5xjq6lrzczfdv5n33rv7dxmihrd5rpirl2f24agfq',
      url='https://archive.archlinux.org/packages/g/geoip-database-extra/geoip-database-extra-20260204-1-any.pkg.tar.zst',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (Shell(_INSTALL),))),
  inputs=(zstd,),
  impure_host_toolchain=True,
  synopsis='GeoLite Legacy IP geolocation databases',
  home_page='https://mailfud.org/geoip-legacy/',
  license='CC-BY-SA-4.0',
)
