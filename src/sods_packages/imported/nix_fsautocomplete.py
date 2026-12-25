# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_dotnet_runtime_fsautocomplete import (
  nix_dotnet_runtime_fsautocomplete,
)

# The Nixpkgs recipe uses buildDotnetModule with a 225-package NuGet graph,
# above the importer's dependency limit.  Upstream publishes the built .NET
# tool package for the same release; it contains the framework-dependent
# fsautocomplete.dll and its managed dependencies, so install it with a
# wrapper around the .NET 10 runtime.
_INSTALL = Shell(
  Text(
    r'''mkdir -p "$out/share/fsautocomplete" "$out/bin" unpacked
python3 -m zipfile -e "$src" unpacked
cp -a unpacked/tools/net10.0/any/. "$out/share/fsautocomplete/"
chmod -R u+w "$out/share/fsautocomplete"
DOTNET=$(printf '%s\n' "$SODS_INPUTS" |
  sed -n 's/^dotnet-runtime-10\.0\.15=//p' | head -n 1)
test -x "$DOTNET/bin/dotnet"
{
  printf '#!/bin/sh\n'
  printf 'root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)\n'
  printf 'exec "%s/bin/dotnet" "$root/share/fsautocomplete/fsautocomplete.dll" "$@"\n' \
    "$DOTNET"
} > "$out/bin/fsautocomplete"
chmod 755 "$out/bin/fsautocomplete"
"$out/bin/fsautocomplete" --version'''
  )
)

nix_fsautocomplete = package(
  name='fsautocomplete',
  version='0.87.0',
  source=origin(
    name='fsautocomplete.0.87.0.nupkg',
    sha256='sha256-Mc9MoJF4QiMRCF0ZVqpqR09g9bIPt4wHY4t5laOeAyI=',
    url=(
      'https://github.com/ionide/FsAutoComplete/releases/download/'
      'v0.87.0/fsautocomplete.0.87.0.nupkg'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_dotnet_runtime_fsautocomplete,),
  impure_host_toolchain=True,
  synopsis='Backend service for rich editing or intellisense features for editors',
  home_page='https://github.com/ionide/FsAutoComplete',
  license='Apache-2.0',
)
