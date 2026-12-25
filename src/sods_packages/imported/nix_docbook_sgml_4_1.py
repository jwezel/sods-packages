# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_unzip import nix_unzip

# Nixpkgs' docbook_sgml_dtd_41 recipe sets dontUnpack and unzips two fixed-output
# fetchurl archives directly in installPhase, so the derivation has no ``src``
# attribute.  Fetch the same DocBook 4.1 DTD and ISO entity archives and install
# them into the same output tree.
_INSTALL = Shell(
  Text(
    r'''set -eu
target="$out/sgml/dtd/docbook-4.1"
mkdir -p "$target"
printf '%s\n' "${SODS_SOURCES:-}" | while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  unzip -q "$path" -d "$target"
done
sed -e 's/iso-/ISO/' -e 's/.gml//' -i "$target/docbook.cat"'''
  )
)

nix_docbook_sgml_4_1 = package(
  name='docbook-sgml-4.1',
  version='4.1',
  sources=(
    origin(
      name='docbk41.zip',
      sha256='04b3gp4zkh9c5g9kvnywdkdfkcqx3kjc04j4mpkr4xk7lgqgrany',
      url='https://www.oasis-open.org/docbook/sgml/4.1/docbk41.zip',
      urls=('https://archive.docbook.org/sgml/4.1/docbk41.zip',),
    ),
    origin(
      name='ISOEnts.zip',
      sha256='1clrkaqnvc1ja4lj8blr0rdlphngkcda3snm7b9jzvcn76d3br6w',
      url='https://xml.coverpages.org/ISOEnts.zip',
      urls=(
        'https://web.archive.org/web/20250220122223/'
        'http://xml.coverpages.org/ISOEnts.zip',
      ),
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_unzip,),
  impure_host_toolchain=True,
  synopsis='DocBook 4.1 SGML Schemas',
  home_page='https://docbook.org/',
  license='DocBook-DTD',
)
