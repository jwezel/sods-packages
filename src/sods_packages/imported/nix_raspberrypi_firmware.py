# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs unpacks the firmware checkout and moves its boot directory into
# share/raspberrypi without configuring or building.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/share/raspberrypi"
mv boot "$out/share/raspberrypi/"'''
  )
)

nix_raspberrypi_firmware = package(
  name='raspberrypi-firmware',
  version='1.20260915',
  source=origin(
    name='source',
    sha256='1656parm14fq7c0w5bvivkkidj96c6ib3ya985jmfscwk2mn775x',
    url='https://github.com/raspberrypi/firmware/archive/1.20260915.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (_INSTALL,)),
  ),
  impure_host_toolchain=True,
  license_free=True,
  synopsis='Firmware for the Raspberry Pi board',
  home_page='https://github.com/raspberrypi/firmware',
  license='LicenseRef-nixos-unfreeRedistributableFirmware',
)
