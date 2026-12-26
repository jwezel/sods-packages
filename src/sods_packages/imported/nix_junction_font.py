# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.pkgs.buildsystems import font_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package

# The Nixpkgs attribute junction-font has the pname ``junction``, which collides
# with the unrelated ``junction`` application already imported from the same
# manifest key.  Package the font under its attribute name so the League of
# Moveable Type collection can depend on it.
nix_junction_font = package(
  name='junction-font',
  version='2014-05-29',
  source=origin(
    name='source',
    sha256='1vqjfxkak03shrqjzg23lb352lxi3lv640s04rzff6fnfgf7da36',
    url='https://github.com/theleagueof/junction/archive/fb73260e86dd301b383cf6cc9ca8e726ef806535.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=font_build_system,
  impure_host_toolchain=True,
  synopsis='Junction is a a humanist sans-serif font',
  home_page='https://www.theleagueofmoveabletype.com/junction',
  license='OFL-1.1',
)
