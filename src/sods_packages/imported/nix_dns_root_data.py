# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs installs root.hints from a fixed-output fetchurl derivation plus the
# root.key and root.ds files stored next to the recipe; the derivation has no
# ``src`` of its own.  Fetch the same three upstream files and install them
# directly into the output.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out"
printf '%s\n' "${SODS_SOURCES:-}" | while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  install -Dm644 "$path" "$out/$name"
done'''
  )
)

nix_dns_root_data = package(
  name='dns-root-data',
  version='2025-04-14',
  sources=(
    origin(
      name='root.hints',
      sha256='0kpi144lpiirim444nsypa9awy636lrpij7mcx41676dz6wbylg2',
      url='https://gitlab.nic.cz/knot/knot-resolver/raw/d9c96ae96f066a85d7/etc/root.hints',
      urls=(
        'https://raw.githubusercontent.com/CZ-NIC/knot-resolver/d9c96ae96f066a85d7/etc/root.hints',
      ),
    ),
    origin(
      name='root.key',
      sha256='1br4p1dcjfwqx7mcifmyvqb3807kbz3sh6rrirv7qnrk8mf4l43r',
      url=(
        'https://raw.githubusercontent.com/NixOS/nixpkgs/'
        '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
        'pkgs/by-name/dn/dns-root-data/root.key'
      ),
    ),
    origin(
      name='root.ds',
      sha256='04fiysqcqkr63d6ps5vavabv9dpjfkvb43af8q4i29zcy582489c',
      url=(
        'https://raw.githubusercontent.com/NixOS/nixpkgs/'
        '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
        'pkgs/by-name/dn/dns-root-data/root.ds'
      ),
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='DNS root data including root hints and DNSSEC root trust anchor + key',
  home_page='https://www.iana.org/domains/root/files',
  license='GPL-3.0-or-later',
)
