# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Shoko targets .NET 8 and needs the ASP.NET Core shared framework.  Nixpkgs
# builds dotnet-aspnetcore_8 from the large dotnet VMR tarball; upstream also
# publishes the same linux-x64 runtime as a self-contained tarball.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/share/dotnet" "$out/bin"
tar xf "$src" -C "$out/share/dotnet"
chmod -R u+w "$out/share/dotnet"
ln -s "$out/share/dotnet/dotnet" "$out/bin/dotnet"'''
  )
)

nix_dotnet_aspnetcore_runtime_8_0_34 = package(
  name='dotnet-aspnetcore-runtime',
  version='8.0.34',
  source=origin(
    name='aspnetcore-runtime-8.0.34-linux-x64.tar.gz',
    sha256='0kzy8kmsg9xjv0ba6kqswspjdwlsw211dmzhwg9v9w2d3cscjrxw',
    url=(
      'https://builds.dotnet.microsoft.com/dotnet/aspnetcore/Runtime/'
      '8.0.34/aspnetcore-runtime-8.0.34-linux-x64.tar.gz'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='ASP.NET Core Runtime 8.0.34',
  home_page='https://dotnet.microsoft.com/',
  license='MIT',
)
