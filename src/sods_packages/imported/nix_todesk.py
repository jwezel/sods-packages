# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs wraps the prebuilt upstream .deb in a buildFHSEnv with no top-level
# source.  Install the upstream Debian package directly and expose its desktop
# launcher from the store output.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out"
dpkg-deb -x "$src" "$out"
chmod -R u+w "$out"
mkdir -p "$out/bin"
ln -sf ../opt/todesk/bin/ToDesk "$out/bin/todesk"
ln -sf ../opt/todesk/bin/ToDesk_Service "$out/bin/todesk-service"'''
  )
)

nix_todesk = package(
  name='todesk',
  version='4.7.2.0',
  source=origin(
    name='todesk-v4.7.2.0-amd64.deb',
    sha256='sha256-v7VpXXFVaKI99RpzUWfAc6eE7NHGJeFrNeUTbVuX+yg=',
    url=(
      'https://web.archive.org/web/20250302114501if_/'
      'https://newdl.todesk.com/linux/todesk-v4.7.2.0-amd64.deb'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  license_free=False,
  synopsis='Remote Desktop Application',
  home_page='https://www.todesk.com/linux.html',
  license='LicenseRef-nixos-unfree',
)
