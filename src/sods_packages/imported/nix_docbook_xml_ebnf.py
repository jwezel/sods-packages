# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs' docbook_xml_ebnf_dtd recipe has no ``src`` attribute: it fetches
# dbebnf.dtd with fetchurl and installs a local catalog file in a custom
# installPhase.  Fetch the same upstream DTD and write the same catalog.
_INSTALL = Shell(
  Text(
    r'''set -eu
target="$out/xml/dtd/docbook-ebnf"
mkdir -p "$target"
cp -p "$src" "$target/dbebnf.dtd"
printf '%s\n' \
  'PUBLIC "-//OASIS//DTD DocBook EBNF Module V1.0//EN"' \
  '       "dbebnf.dtd"' > "$target/docbook-ebnf.cat"'''
  )
)

nix_docbook_xml_ebnf = package(
  name='docbook-xml-ebnf',
  version='1.2b1',
  source=origin(
    name='dbebnf.dtd',
    sha256='0min5dsc53my13b94g2yd65q1nkjcf4x1dak00bsc4ckf86mrx95',
    url='https://www.oasis-open.org/docbook/xml/ebnf/1.2b1/dbebnf.dtd',
    urls=('https://docs.oasis-open.org/docbook/xml/ebnf/1.2b1/dbebnf.dtd',),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='DocBook EBNF DTD',
  home_page='https://docbook.org/',
  license='DocBook-DTD',
)
