# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_blackout import nix_blackout
from sods_packages.imported.nix_chunk import nix_chunk
from sods_packages.imported.nix_fanwood import nix_fanwood
from sods_packages.imported.nix_goudy_bookletter_1911 import nix_goudy_bookletter_1911
from sods_packages.imported.nix_junction_font import nix_junction_font
from sods_packages.imported.nix_knewave import nix_knewave
from sods_packages.imported.nix_league_gothic import nix_league_gothic
from sods_packages.imported.nix_league_script_number_one import (
  nix_league_script_number_one,
)
from sods_packages.imported.nix_league_spartan import nix_league_spartan
from sods_packages.imported.nix_linden_hill import nix_linden_hill
from sods_packages.imported.nix_orbitron import nix_orbitron
from sods_packages.imported.nix_ostrich_sans import nix_ostrich_sans
from sods_packages.imported.nix_prociono import nix_prociono
from sods_packages.imported.nix_raleway import nix_raleway
from sods_packages.imported.nix_sniglet import nix_sniglet
from sods_packages.imported.nix_sorts_mill_goudy import nix_sorts_mill_goudy
from sods_packages.imported.nix_the_neue_black import nix_the_neue_black

# Nixpkgs builds league-of-moveable-type as a symlinkJoin of the individual
# League of Moveable Type font packages.  Merge their outputs into one
# collection with the same layout.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out"
while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  if [ -d "$path" ]; then
    cp -R "$path/." "$out/"
    chmod -R u+w "$out"
  fi
done <<EOF
$SODS_INPUTS
EOF'''
  )
)

nix_league_of_moveable_type = package(
  name='league-of-moveable-type',
  version='0',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(
    nix_the_neue_black,
    nix_blackout,
    nix_chunk,
    nix_fanwood,
    nix_goudy_bookletter_1911,
    nix_junction_font,
    nix_knewave,
    nix_league_gothic,
    nix_league_script_number_one,
    nix_league_spartan,
    nix_linden_hill,
    nix_orbitron,
    nix_ostrich_sans,
    nix_prociono,
    nix_raleway,
    nix_sniglet,
    nix_sorts_mill_goudy,
  ),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='Font Collection by The League of Moveable Type',
  home_page='https://www.theleagueofmoveabletype.com/',
  license='OFL-1.1',
)
