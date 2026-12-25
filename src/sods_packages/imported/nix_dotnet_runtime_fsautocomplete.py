# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# FsAutoComplete 0.87.0 targets .NET 10.  Nixpkgs builds the runtime from the
# dotnet VMR tarball; upstream also publishes the same linux-x64 runtime as a
# self-contained tarball, which is enough to run the release tool package.
_INSTALL = Shell(
  Text(
    r'''mkdir -p "$out/share/dotnet" "$out/bin"
tar xf "$src" -C "$out/share/dotnet"
chmod -R u+w "$out/share/dotnet"
ln -s "$out/share/dotnet/dotnet" "$out/bin/dotnet"'''
  )
)

nix_dotnet_runtime_fsautocomplete = package(
  name='dotnet-runtime',
  version='10.0.15',
  source=origin(
    name='dotnet-runtime-10.0.15-linux-x64.tar.gz',
    sha256='sha256-b9b5ApAI4JhScfO9KF3p7+JJ44Q4zS6kMeP4pbJCCBU=',
    url=(
      'https://builds.dotnet.microsoft.com/dotnet/Runtime/10.0.15/'
      'dotnet-runtime-10.0.15-linux-x64.tar.gz'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='.NET runtime',
  home_page='https://dotnet.microsoft.com/',
  license='MIT',
)
