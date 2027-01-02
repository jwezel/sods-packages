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

nix_docbook_xml_4_3 = package(
  name='docbook-xml-4.3',
  version='4.3',
  source=origin(
    name='docbook-xml-4.3.zip',
    sha256='0r1l2if1z4wm2v664sqdizm4gak6db1kx9y50jq89m3gxaa8l1i3',
    url='https://www.oasis-open.org/docbook/xml/4.3/docbook-xml-4.3.zip',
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
