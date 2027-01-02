# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs defines dri-pkgconfig-stub with writeTextFile: a source-less
# pkg-config stub pointing at the Mesa driver link.  Recreate the same file
# under $out/lib/pkgconfig instead of importing the source-less derivation.
# The stub text is authored by Nixpkgs (MIT); Nixpkgs sets no license metadata.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/lib/pkgconfig"
cat > "$out/lib/pkgconfig/dri.pc" <<'EOF'
dridriverdir=/run/opengl-driver/lib/dri

Name: dri
Version: 25.0
Description: Nixpkgs graphics driver path stub
EOF'''
  )
)

nix_dri_pkgconfig_stub = package(
  name='dri-pkgconfig-stub',
  version='0',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  license_free=True,
  synopsis='Nixpkgs graphics driver path pkg-config stub',
  license='MIT',
  needs_source_dir=False,
)
