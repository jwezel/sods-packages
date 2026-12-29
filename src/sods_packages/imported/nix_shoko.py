# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_dotnet_aspnetcore_runtime_8_0_34 import (
  nix_dotnet_aspnetcore_runtime_8_0_34,
)
from sods_packages.imported.nix_rhash import nix_rhash

# The Nixpkgs recipe uses buildDotnetModule with a 515-package NuGet graph,
# above the importer's dependency limit.  Upstream publishes the built .NET
# backend for the same release; install it with a wrapper around the .NET 8
# ASP.NET Core runtime.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/share/shoko" "$out/bin" unpacked
python3 -m zipfile -e "$src" unpacked
cp -a unpacked/publish/. "$out/share/shoko/"
chmod -R u+w "$out/share/shoko"
DOTNET=$(printf '%s\n' "$SODS_INPUTS" |
  sed -n 's/^dotnet-aspnetcore-runtime=//p' | head -n 1)
RHASH=$(printf '%s\n' "$SODS_INPUTS" |
  sed -n 's/^rhash=//p' | head -n 1)
test -x "$DOTNET/bin/dotnet"
{
  printf '#!/bin/sh\n'
  printf 'root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)\n'
  printf 'export PATH="%s/bin:%s/bin:$PATH"\n' "$DOTNET" "$RHASH"
  printf 'exec "%s/bin/dotnet" "$root/share/shoko/Shoko.CLI.dll" "$@"\n' \
    "$DOTNET"
} > "$out/bin/Shoko.CLI"
chmod 755 "$out/bin/Shoko.CLI"'''
  )
)

nix_shoko = package(
  name='shoko',
  version='5.3.3',
  source=origin(
    name='Shoko.CLI_Framework_any-x64.zip',
    sha256='0386l21swmn61rm2pmiibh781wb7qixfkigs0czpadqqmxaq7lb8',
    url=(
      'https://github.com/ShokoAnime/ShokoServer/releases/download/'
      'v5.3.3/Shoko.CLI_Framework_any-x64.zip'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(
    nix_dotnet_aspnetcore_runtime_8_0_34,
    nix_rhash,
  ),
  impure_host_toolchain=True,
  synopsis='Backend for the Shoko anime management system',
  home_page='https://github.com/ShokoAnime/ShokoServer',
  license='MIT',
)
