# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.phases import Phase, Phases, Shell
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_unzip import nix_unzip

_INSTALL = Text(
  r'''mkdir -p "$out/xml/dtd/docbook"
cp -a . "$out/xml/dtd/docbook"
find "$out/xml/dtd/docbook" -type f -exec chmod -x {} \;'''
)

nix_docbook_xml_4_2 = package(
  name='docbook-xml-4.2',
  version='4.2',
  source=origin(
    name='docbook-xml-4.2.zip',
    sha256='18hgwvmywh6a5jh38szjmg3hg2r4v5lb6r3ydc3rd8cp9wg61i5c',
    url='https://www.oasis-open.org/docbook/xml/4.2/docbook-xml-4.2.zip',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (Shell(_INSTALL),)),
  ),
  inputs=(
    nix_unzip,
  ),
  impure_host_toolchain=True,
  synopsis='',
  home_page='',
  license='DocBook-DTD',
)
