# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs exposes nxwitness-client as a source-less buildFHSEnv wrapper around
# a fetchurl .deb, so the root attribute has no source metadata and SODS has no
# FHS environment builder.  Install the upstream Debian package directly and
# launch the client with the bundled runtime libraries.
_INSTALL = Shell(
  Text(
    r'''set -eu
unpacked="$TMPDIR/nxwitness-unpacked"
mkdir -p "$unpacked" "$out"
dpkg-deb -x "$src" "$unpacked"
version_dir="$unpacked/opt/networkoptix/client/6.0.6.41837"
cp -a "$version_dir/." "$out/"
chmod -R u+w "$out"
printf '#!/bin/sh\nexport LD_LIBRARY_PATH="%s/lib:%s/lib/stdcpp${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"\nexec "%s/bin/nxwitness_client" "$@"\n' \
  "$out" "$out" "$out" > "$out/bin/nxwitness-client"
chmod 755 "$out/bin/nxwitness-client"'''
  )
)

nix_nxwitness_client = package(
  name='nxwitness-client',
  version='6.0.6.41837',
  source=origin(
    name='nxwitness-client-6.0.6.41837-linux_x64.deb',
    sha256='sha256-qp3frZqVr6nJonUrcyM2xIliWkwf4aSge3oyWkrzzSs=',
    url=(
      'https://updates.networkoptix.com/default/41837/linux/'
      'nxwitness-client-6.0.6.41837-linux_x64.deb'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  license_free=False,
  synopsis='Desktop Client for Nx Witness Video Systems',
  home_page='https://nxvms.com/',
  license='LicenseRef-nixos-unfree',
)
