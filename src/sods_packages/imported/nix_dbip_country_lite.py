# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

_INSTALL = Shell(
  Text(
    r'''set -eu
gzip -dc "$src" > dbip-country-lite.mmdb
install -Dm444 dbip-country-lite.mmdb "$out/share/dbip/dbip-country-lite.mmdb"'''
  )
)

nix_dbip_country_lite = package(
  name='dbip-country-lite',
  version='2026-12',
  source=origin(
    name='dbip-country-lite-2026-12.mmdb.gz',
    sha256='08f521xs7zzj9ara2wawq25h1y8v3llq9z2brvm096b2lyzbcz9p',
    url='https://download.db-ip.com/free/dbip-country-lite-2026-12.mmdb.gz',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Free IP to Country Lite database by DB-IP',
  home_page='https://db-ip.com/db/download/ip-to-country-lite',
  license='CC-BY-4.0',
)
