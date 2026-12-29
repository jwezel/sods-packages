# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs fetches the scalafmt CLI through coursier and wraps it with a JRE;
# there is no source checkout.  Upstream publishes GraalVM native binaries for
# each release, so install the x86_64 Linux one directly.
_INSTALL = Shell(
  Text(
    r'''mkdir -p "$out/bin"
python3 -m zipfile -e "$src" .
install -m755 scalafmt "$out/bin/scalafmt"'''
  )
)

nix_scalafmt = package(
  name='scalafmt',
  version='3.11.5',
  source=origin(
    name='scalafmt-x86_64-pc-linux.zip',
    sha256='0awcxm0pc9kz5x94bfbyafjfmn490kf99cqlm9nz1vry376483kv',
    url=(
      'https://github.com/scalameta/scalafmt/releases/download/'
      'v3.11.5/scalafmt-x86_64-pc-linux.zip'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Opinionated code formatter for Scala',
  home_page='http://scalameta.org/scalafmt',
  license='Apache-2.0',
)
