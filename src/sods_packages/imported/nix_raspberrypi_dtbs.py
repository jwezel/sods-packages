# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_raspberrypi_firmware import (
  nix_raspberrypi_firmware,
)

# Nixpkgs builds this package from the Raspberry Pi firmware's prebuilt DTBs
# with a custom buildCommand and no source of its own.  Copy the DTBs from the
# firmware input and recreate the compatibility names u-boot expects.
_INSTALL = Shell(
  Text(
    r'''set -eu
firmware=
while IFS='=' read -r name path; do
  case "$name" in
    raspberrypi-firmware) firmware=$path ;;
  esac
done <<EOF
${SODS_INPUTS:-}
EOF
if [ -z "$firmware" ]; then
  echo 'raspberrypi-dtbs: missing raspberrypi-firmware input' >&2
  exit 1
fi
mkdir -p "$out/broadcom"
cd "$out/broadcom"
cp "$firmware"/share/raspberrypi/boot/bcm*.dtb .
cp bcm2708-rpi-zero-w.dtb bcm2835-rpi-zero-w.dtb
cp bcm2708-rpi-b.dtb bcm2835-rpi-a.dtb
cp bcm2708-rpi-b.dtb bcm2835-rpi-b.dtb
cp bcm2708-rpi-b.dtb bcm2835-rpi-b-rev2.dtb
cp bcm2708-rpi-b-plus.dtb bcm2835-rpi-a-plus
cp bcm2708-rpi-b-plus.dtb bcm2835-rpi-b-plus
cp bcm2708-rpi-b-plus.dtb bcm2835-rpi-zero.dtb
cp bcm2708-rpi-cm.dtb bcm2835-rpi-cm.dtb
cp bcm2709-rpi-2-b.dtb bcm2836-rpi-2-b.dtb
cp bcm2710-rpi-3-b.dtb bcm2837-rpi-3-b.dtb
cp bcm2710-rpi-3-b-plus.dtb bcm2837-rpi-3-b-plus.dtb
cp bcm2710-rpi-cm3.dtb bcm2837-rpi-cm3.dtb
cp bcm2711-rpi-4-b.dtb bcm2838-rpi-4-b.dtb'''
  )
)

nix_raspberrypi_dtbs = package(
  name='raspberrypi-dtbs',
  version='1.20260915',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_raspberrypi_firmware,),
  impure_host_toolchain=True,
  license_free=True,
  synopsis='DTBs for the Raspberry Pi',
  home_page='https://github.com/raspberrypi/firmware',
  license='LicenseRef-nixos-unfreeRedistributableFirmware',
)
