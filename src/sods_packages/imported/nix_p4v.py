# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs wraps the prebuilt p4v tarball in a source-less derivation whose
# source is bound in a local `srcs` attribute, so the importer cannot see it.
# Install the upstream release directly, keeping the bundled Qt 6 libraries,
# and patch the launcher scripts so they do not try to create libssl/libcrypto
# symlinks inside the read-only store (matching the Nixpkgs libs.patch).
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out"
cp -a bin lib "$out"
for script in "$out/bin/p4v" "$out/bin/p4admin" "$out/bin/p4merge"; do
  sed -i \
    '/# check for symbolic links for libssl.so and libcrypto.so/,/^    fi$/d' \
    "$script"
done'''
  )
)

nix_p4v = package(
  name='p4v',
  version='2026.1-2933292',
  source=origin(
    name='p4v.tgz',
    sha256='sha256-MkPLIzPqEPFkzUnO/okd6MWPu+dlxQ/n5CXXOjP5Ulo=',
    url=(
      'https://filehost.perforce.com/perforce/r26.1/'
      'bin.linux26x86_64/p4v.tgz'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (_INSTALL,)),
  ),
  impure_host_toolchain=True,
  synopsis='Perforce Helix Visual Client',
  home_page='https://www.perforce.com',
  license='Unfree',
)
