# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs wraps the prebuilt CockroachDB release binary in buildFHSEnv, which
# hides the fetchzip source from the metadata importer.  Fetch the same
# upstream tarball with its fetchzip NAR hash and install the binary and
# bundled libgeos libraries directly.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/bin" "$out/lib"
install -m 0755 "$src/cockroach" "$out/bin/cockroach"
ln -s cockroach "$out/bin/cockroachdb"
cp -a "$src/lib/." "$out/lib/"
chmod -R u+w "$out"'''
  )
)

nix_cockroachdb = package(
  name='cockroachdb',
  version='23.1.14',
  source=origin(
    name='source',
    sha256='1zffm815j671skjvyv1l8fnsx14l5f7j6b43fqms1x7gxh9q3042',
    url='https://binaries.cockroachdb.com/cockroach-v23.1.14.linux-amd64.tgz',
    recursive=True,
    directory=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Scalable, survivable, strongly-consistent SQL database',
  home_page='https://www.cockroachlabs.com',
  license='BUSL-1.1 OR MIT OR ',
)
