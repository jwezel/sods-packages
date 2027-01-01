# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_pkg_7zz_rar import nix_pkg_7zz_rar

# Nixpkgs builds this firmware blob with a custom fixed-output builder that
# downloads a byte range of Apple's Boot Camp archive and splices it into a
# gzip stream to obtain AppleCamera64.exe.  Fetch the complete archive instead
# and extract the same member with 7-Zip, then carve the calibration tables from
# AppleCamera.sys exactly as the Nix recipe does.
_INSTALL = Shell(
  Text(
    r'''mkdir -p work
cd work
7zz x -y "$src" "BootCamp/Drivers/Apple/AppleCamera64.exe"
7zz x -y BootCamp/Drivers/Apple/AppleCamera64.exe AppleCamera.sys
dd bs=1 skip=1663920 count=33060 if=AppleCamera.sys of=9112_01XX.dat
dd bs=1 skip=1644880 count=19040 if=AppleCamera.sys of=1771_01XX.dat
dd bs=1 skip=1606800 count=19040 if=AppleCamera.sys of=1871_01XX.dat
dd bs=1 skip=1625840 count=19040 if=AppleCamera.sys of=1874_01XX.dat
mkdir -p "$out/lib/firmware/facetimehd"
cp -a ./*.dat "$out/lib/firmware/facetimehd"'''
  )
)

nix_facetimehd_calibration = package(
  name='facetimehd-calibration',
  version='5.1.5769',
  source=origin(
    name='bootcamp5.1.5769.zip',
    sha256='07jbh6d0djcvcgj5hhkkw7d6mvcl228yb8rp0a2qqw20ya72rpjf',
    url=(
      'https://download.info.apple.com/Mac_OS_X/'
      '031-30890-20150812-ea191174-4130-11e5-a125-930911ba098f/'
      'bootcamp5.1.5769.zip'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_pkg_7zz_rar,),
  impure_host_toolchain=True,
  license_free=False,
  synopsis='facetimehd calibration',
  home_page='https://support.apple.com/kb/DL1837',
  license='LicenseRef-nixos-unfree',
)
