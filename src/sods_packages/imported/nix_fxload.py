# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs' fxload recipe is a source-less wrapper that links the fxload
# binary from libusb's examples directory, built with --enable-examples-build.
# Build that example from the libusb release tarball directly.
_INSTALL = Text(r'''mkdir -p "$out/bin"
if [ -f examples/.libs/fxload ]; then
  install -m755 examples/.libs/fxload "$out/bin/fxload"
else
  install -m755 examples/fxload "$out/bin/fxload"
fi''')

_PHASES = (
  gnu_build_system.phases
  .delete('check')
  .delete('make-dynamic-linker-cache')
  .delete('install-license-files')
  .delete('compress-documentation')
  .replace('install', (Shell(_INSTALL),))
)

nix_fxload = package(
  name='fxload',
  version='1.0.30',
  source=origin(
    name='source',
    sha256='1jhxnfxfxd2rhc67qrlq64rdlnr6czg5hhz0k8v9ia6jbf3kq2xa',
    url='https://github.com/libusb/libusb/archive/refs/tags/v1.0.30.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=gnu_build_system,
  configure_flags=(
    Text('--disable-udev'),
    Text('--disable-shared'),
    Text('--enable-examples-build'),
  ),
  phases=Phases.of(*_PHASES.items),
  impure_host_toolchain=True,
  synopsis='Tool to upload firmware to into an21, fx, fx2, fx2lp and fx3 ez-usb devices',
  home_page='https://github.com/libusb/libusb',
  license='GPL-2.0-only',
)
