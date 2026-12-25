# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs' dotnetbuildhelpers recipe has no ``src`` attribute: it is a
# runCommand that copies five helper scripts stored next to the recipe in
# Nixpkgs itself.  Fetch those scripts from the pinned Nixpkgs revision and
# install them into bin with the same names.
_NIXPKGS_REV = '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6'
_NIXPKGS_RAW = (
  'https://raw.githubusercontent.com/NixOS/nixpkgs/'
  f'{_NIXPKGS_REV}/pkgs/by-name/do/dotnetbuildhelpers/'
)
_SCRIPTS = (
  (
    'create-pkg-config-for-dll.sh',
    'sha256-fPpYIsQRUpYzwSDvHeJ2f8noetqUA73WLnGiXg7519Q=',
  ),
  (
    'patch-fsharp-targets.sh',
    'sha256-r78zZaPJ8dYttBBiIkKPIu5eN9IRSbQ6Fal04GNk82I=',
  ),
  (
    'remove-duplicated-dlls.sh',
    'sha256-0kmpQvXC1+mrMp5mvUvfD4cbCoImoCpK4iti6UkW9tM=',
  ),
  (
    'placate-nuget.sh',
    'sha256-g0UQme0CjTRXPL/mlptyDnc8+gU6Yk7TNOwdzL1rjEQ=',
  ),
  (
    'placate-paket.sh',
    'sha256-3/N9a2FJLgUCaIsRjmLvd82U0skzbtTcc/IEfmmJh1o=',
  ),
)

_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/bin"
while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  install -Dm755 "$path" "$out/bin/$name"
done <<EOF
${SODS_SOURCES:-}
EOF'''
  )
)

nix_dotnetbuildhelpers = package(
  name='dotnetbuildhelpers',
  version='0',
  sources=tuple(
    origin(
      name=name,
      sha256=sha256,
      url=f'{_NIXPKGS_RAW}{name}',
    )
    for name, sha256 in _SCRIPTS
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Build helpers for .NET packages',
  home_page='https://github.com/NixOS/nixpkgs',
  license='MIT',
)
