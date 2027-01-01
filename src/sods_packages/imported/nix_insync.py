# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs wraps the prebuilt upstream .deb in a buildFHSEnv with no top-level
# source, and SODS has no FHS environment builder.  Install the upstream Debian
# package directly, keeping its bundled runtime libraries beside the binary,
# and launch it through a small wrapper that points at the store output.
_INSTALL = Shell(
  Text(
    r'''set -eu
unpacked="$TMPDIR/insync-unpacked"
mkdir -p "$unpacked" "$out"
dpkg-deb -x "$src" "$unpacked"
rm -rf "$unpacked/usr/lib/insync/PySide2/Qt/qml"
cp -a "$unpacked/usr/." "$out/"
chmod -R u+w "$out"
rm -f "$out/bin/insync"
printf '#!/bin/sh\nexport LD_LIBRARY_PATH="%s/lib/insync${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"\nexec "%s/lib/insync/insync" "$@"\n' "$out" "$out" > "$out/bin/insync"
chmod 755 "$out/bin/insync"'''
  )
)

nix_insync = package(
  name='insync',
  version='3.9.11.60043',
  source=origin(
    name='insync_3.9.11.60043-forky_amd64.deb',
    sha256='sha256-FaNsdye/EjZUBsZZr2bLfkQ+OgyfQ53UEgR+YSeBczs=',
    url=(
      'https://cdn.insynchq.com/builds/linux/3.9.11.60043/'
      'insync_3.9.11.60043-forky_amd64.deb'
    ),
    urls=(
      'https://web.archive.org/web/20260929183129/'
      'https://cdn.insynchq.com/builds/linux/3.9.11.60043/'
      'insync_3.9.11.60043-forky_amd64.deb',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  license_free=False,
  synopsis='Google Drive sync and backup with multiple account support',
  home_page='https://www.insynchq.com',
  license='LicenseRef-nixos-unfree',
)
