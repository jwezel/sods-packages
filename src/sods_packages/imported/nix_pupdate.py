# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds pupdate from source with buildDotnetModule and a 237-node
# NuGet/dotnet dependency graph (above the importer limit).  Upstream publishes
# a self-contained single-file Linux binary release whose JSON data files are
# fetched from GitHub at runtime, so the release zip is the complete user
# artifact.
_INSTALL = Shell(
  Text(
    r'''mkdir -p unpacked
python3 -m zipfile -e "$src" unpacked
install -D -m 755 unpacked/pupdate "$out/bin/pupdate"'''
  )
)

nix_pupdate = package(
  name='pupdate',
  version='5.10.2',
  source=origin(
    name='pupdate_linux.zip',
    sha256='1djnlgxr6a2y1f7w606n20nxjin3jvqnfldh9rgymk941622nwql',
    url=(
      'https://github.com/mattpannella/pupdate/releases/download/'
      '5.10.2/pupdate_linux.zip'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Update utility for the openFPGA cores, firmware, and other stuff on your Analogue Pocket',
  home_page='https://github.com/mattpannella/pupdate',
  license='MIT',
)
