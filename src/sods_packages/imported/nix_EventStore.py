# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds EventStore from source with buildDotnetModule and a 473-node
# dependency graph (NuGet packages plus the .NET SDK/runtime), above the
# importer limit.  Upstream publishes a self-contained linux-x64 release bundle
# with the .NET runtime and native libraries already staged, so install that
# bundle directly.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/lib/eventstore" "$out/bin"
tar xzf "$src" -C "$out/lib/eventstore"
chmod -R u+w "$out/lib/eventstore"
printf '#!/bin/sh\ndir="%s/lib/eventstore"\nLD_LIBRARY_PATH="$dir${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"\nexport LD_LIBRARY_PATH\nexec "$dir/eventstored" "$@"\n' \
  "$out" > "$out/bin/EventStore.ClusterNode"
chmod 755 "$out/bin/EventStore.ClusterNode"'''
  )
)

nix_EventStore = package(
  name='EventStore',
  version='24.10.6',
  source=origin(
    name='eventstoredb-24.10.6-ee-linux-x64.tar.gz',
    sha256='sha256-wtoY9x2+CeDebb/MhrG7oR0g30LLtRIqzTVK1n9C8YM=',
    url=(
      'https://github.com/kurrent-io/KurrentDB/releases/download/'
      'v24.10.6/eventstoredb-24.10.6-ee-linux-x64.tar.gz'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Event sourcing database with processing logic in JavaScript',
  home_page='https://github.com/kurrent-io/KurrentDB',
  license='BSD-3-Clause',
)
