# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Upstream builds the Electron application with npm and electron-builder, which
# the importer's GNU build system cannot drive.  Use the official release
# package instead and expose its bundled Electron binary as bin/drawio.
_INSTALL = Text(r'''mkdir -p "$out/bin"
dpkg-deb -x "$src" "$out"
chmod -R u+w "$out"
ln -s ../opt/drawio/drawio "$out/bin/drawio"
''')

nix_drawio = package(
  name='drawio',
  version='32.6.10',
  source=origin(
    name='drawio-amd64-32.6.10.deb',
    sha256='0g7qb8yg4165vrx91rydwby20asrj6c7f5ki1dnf1d4cwspzm5pw',
    url='https://github.com/jgraph/drawio-desktop/releases/download/v32.6.10/drawio-amd64-32.6.10.deb',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (Shell(_INSTALL),))),
  impure_host_toolchain=True,
  synopsis='Desktop version of draw.io for creating diagrams',
  home_page='https://about.draw.io/',
  license='GPL-3.0-only',
)
