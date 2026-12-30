# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs defines trezor-udev-rules with dontUnpack = true and a single
# fetchurl of the upstream 51-trezor.rules file, so the derivation has no
# fetchable src.  Fetch the same rules file and apply the recipe's
# substitution (GROUP="plugdev" -> GROUP="trezord", drop udev-acl).
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/lib/udev/rules.d"
sed \
  -e 's/GROUP="plugdev"/GROUP="trezord"/' \
  -e 's/, TAG+="udev-acl"//' \
  "$src" > "$out/lib/udev/rules.d/51-trezor.rules"
chmod 644 "$out/lib/udev/rules.d/51-trezor.rules"'''
  )
)

nix_trezor_udev_rules = package(
  name='trezor-udev-rules',
  version='unstable-2019-07-17',
  source=origin(
    name='51-trezor.rules',
    sha256='0vlxif89nsqpbnbz1vwfgpl1zayzmq87gw1snskn0qns6x2rpczk',
    url=(
      'https://raw.githubusercontent.com/trezor/trezor-firmware/'
      '68a3094b0a8e36b588b1bcb58c34a2c9eafc0dca/common/udev/'
      '51-trezor.rules'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='Udev rules for Trezor',
  home_page='https://github.com/trezor/trezor-firmware/tree/master/common/udev',
  license='GPL-3.0',
)
