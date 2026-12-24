# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import copy_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# ArchiSteamFarm's Nix dependency graph expands to 184 NuGet packages, above
# the importer limit.  Upstream publishes a self-contained linux-x64 release
# archive with the bundled .NET runtime, plugins and web UI; install that tree
# and expose the executable instead of reconstructing the NuGet graph.
_INSTALL = Shell(
  Text(
    'mkdir -p "$out/lib/archisteamfarm" "$out/bin"\n'
    'cp -a "$src/." "$out/lib/archisteamfarm/"\n'
    'chmod -R u+w "$out/lib/archisteamfarm"\n'
    'ln -s ../lib/archisteamfarm/ArchiSteamFarm "$out/bin/ArchiSteamFarm"'
  )
)

nix_archisteamfarm = package(
  name='archisteamfarm',
  version='7.0.1.2',
  source=origin(
    name='ASF-linux-x64.zip',
    sha256='0q9kr99xgixy6kfmzsq9c7s6pn40r989ajlw09mzfgjgcy50k1mx',
    url='https://github.com/JustArchiNET/ArchiSteamFarm/releases/download/7.0.1.2/ASF-linux-x64.zip',
    recursive=True,
    directory=True,
  ),
  build_system=copy_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Application with primary purpose of idling Steam cards from multiple accounts simultaneously',
  home_page='https://github.com/JustArchiNET/ArchiSteamFarm',
  license='Apache-2.0',
)
