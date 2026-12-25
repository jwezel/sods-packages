# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs wraps the source build in buildFHSEnv, so the root attribute exposes
# no fetchable source.  Upstream publishes a Debian package for the same
# release; install it directly and expose the client tools in bin.
_INSTALL = Shell(
  Text(
    r'''set -eu
unpacked="$TMPDIR/fah-client-unpacked"
mkdir -p "$unpacked" "$out/bin"
dpkg-deb -x "$src" "$unpacked"
cp -a "$unpacked/usr" "$out/usr"
ln -sf "$out/usr/bin/fah-client" "$out/bin/fah-client"
ln -sf "$out/usr/bin/fahctl" "$out/bin/fahctl"
chmod -R u+w "$out"'''
  )
)

nix_fah_client = package(
  name='fah-client',
  version='8.5.6',
  source=origin(
    name='fah-client_8.5.6_amd64.deb',
    sha256='1zmfzmhywk6w3bqqga9l8vrs86g923br78g3h4m9gjx16d0f0gb4',
    url=(
      'https://download.foldingathome.org/releases/public/fah-client/'
      'debian-10-64bit/release/fah-client_8.5.6_amd64.deb'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Folding@home client',
  home_page='https://foldingathome.org/',
  license='GPL-3.0',
)
