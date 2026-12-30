# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs defines uhk-udev-rules as a source-less derivation that copies
# 50-uhk60.rules out of the uhk-agent AppImage.  Fetch the same rules file
# from the upstream agent repository tag instead.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/lib/udev/rules.d"
cp "$src" "$out/lib/udev/rules.d/50-uhk60.rules"
chmod 644 "$out/lib/udev/rules.d/50-uhk60.rules"'''
  )
)

nix_uhk_udev_rules = package(
  name='uhk-udev-rules',
  version='11.0.0',
  source=origin(
    name='50-uhk60.rules',
    sha256='18nfg7p3ivzrrj86sawj6bs797gr7aqypy3r8v0s6qabdqw2bd1b',
    url=(
      'https://raw.githubusercontent.com/UltimateHackingKeyboard/agent/'
      'v11.0.0/rules/50-uhk60.rules'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='udev rules for UHK keyboards from https://ultimatehackingkeyboard.com',
  home_page='https://ultimatehackingkeyboard.com',
  license='unfreeRedistributable',
)
