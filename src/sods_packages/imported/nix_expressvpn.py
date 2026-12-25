# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs ``expressvpn`` is a source-less wrapper around an unfree Debian
# package: expressvpnBase unpacks the .deb and the top-level derivation only
# symlinks its binaries, while expressvpnd is re-exposed through buildFHSEnv.
# Fetch the upstream .deb directly and install its usr tree.
_INSTALL = Shell(
  Text(
    r'''set -eu
dpkg-deb -x "$src" unpacked
mkdir -p "$out"
cp -a unpacked/usr/. "$out/"
if [ -e "$out/sbin/expressvpnd" ] && [ ! -e "$out/bin/expressvpnd" ]; then
  ln -s ../sbin/expressvpnd "$out/bin/expressvpnd"
fi
rm -rf unpacked'''
  )
)

nix_expressvpn = package(
  name='expressvpn',
  version='3.52.0.2',
  source=origin(
    name='source',
    sha256='sha256-cDZ9R+MA3FXEto518bH4/c1X4W9XxgTvXns7zisylew=',
    url='https://www.expressvpn.works/clients/linux/expressvpn_3.52.0.2-1_amd64.deb',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='CLI client for ExpressVPN',
  home_page='https://www.expressvpn.com',
  license='Unfree',
)
