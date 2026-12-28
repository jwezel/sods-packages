# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs wraps the prebuilt nrfutil tarball in a symlinkJoin that also adds
# nrfutil-completion and propagates libusb1 and segger-jlink-headless into the
# runtime environment.  The main binary only links against glibc and runs
# directly; segger-jlink-headless cannot be fetched with a plain HTTP GET (its
# download form requires a POSTed licence acceptance field) and libusb1 is
# only used by optional device extensions, so install the core binary as-is.
_INSTALL = Shell(
  Text(
    r'''mkdir -p "$out"
cp -a data/. "$out"/'''
  )
)

nix_nrfutil = package(
  name='nrfutil',
  version='8.2.0',
  source=origin(
    name='nrfutil-x86_64-unknown-linux-gnu-8.2.0.tar.gz',
    sha256='sha256-+r6EGY7+BFp83MnVEyZpwbwssWj2Hbk/ImGuT9mA5z8=',
    url=(
      'https://files.nordicsemi.com/artifactory/swtools/external/nrfutil/'
      'packages/nrfutil/nrfutil-x86_64-unknown-linux-gnu-8.2.0.tar.gz'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (_INSTALL,)),
  ),
  impure_host_toolchain=True,
  synopsis='CLI tool for managing Nordic Semiconductor devices',
  home_page=(
    'https://www.nordicsemi.com/Products/Development-tools/nRF-Util'
  ),
  license='Unfree',
)
