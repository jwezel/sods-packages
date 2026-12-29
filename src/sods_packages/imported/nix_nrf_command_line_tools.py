# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_libusb import nix_libusb
from sods_packages.imported.nix_systemd_minimal_libs import nix_systemd_minimal_libs

# Nixpkgs unpacks the Nordic tarball, disables configure/build, and copies the
# prebuilt binaries, libraries, headers and tools into the output.
_INSTALL = Text(
  r'''rm -rf ./python
mkdir -p "$out"
cp -r * "$out"'''
)

nix_nrf_command_line_tools = package(
  name='nrf-command-line-tools',
  version='10.23.2',
  source=origin(
    name='nrf-command-line-tools-10.23.2_linux-amd64.tar.gz',
    sha256='1j0fvswm7ayy3y6d6jpl7lkwjl7s70wb41kicl4yzc47bmg6vgyc',
    url='https://nsscprodmedia.blob.core.windows.net/prod/software-and-other-downloads/desktop-software/nrf-command-line-tools/sw/versions-10-x-x/10-23-2/nrf-command-line-tools-10.23.2_linux-amd64.tar.gz',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (Shell(_INSTALL),)),
  ),
  inputs=(
    nix_systemd_minimal_libs,
    nix_libusb,
  ),
  impure_host_toolchain=True,
  synopsis='Nordic Semiconductor nRF Command Line Tools',
  home_page='https://www.nordicsemi.com/Products/Development-tools/nRF-Command-Line-Tools',
  license='',
)
