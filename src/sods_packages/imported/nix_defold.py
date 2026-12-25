# Manual package for the Nixpkgs buildFHSEnv binary wrapper.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

_INSTALL = Text(r'''mkdir -p "$out/share/defold/packages" \
  "$out/share/icons/hicolor/512x512/apps" \
  "$out/bin"
install -m 755 -D Defold "$out/share/defold/Defold"
install -m 644 -D config "$out/share/defold/config"
install -m 444 -D logo_blue.png "$out/share/defold/logo_blue.png"
install -m 444 -D logo_blue.png \
  "$out/share/icons/hicolor/512x512/apps/defold.png"
cp -a packages/defold-*.jar "$out/share/defold/packages/"
for jdk in packages/jdk-*; do
  [ -d "$jdk" ] && cp -a "$jdk" "$out/share/defold/packages/"
done
ln -s ../share/defold/Defold "$out/bin/Defold"
''')

nix_defold = package(
  name='defold',
  version='1.14.2',
  source=origin(
    name='Defold-x86_64-linux.tar.gz',
    sha256='1wqndv3h03gv41bl1v0hv821ml31k48h58661kb0xr4dg0my329y',
    url='https://github.com/defold/defold/releases/download/1.14.2/Defold-x86_64-linux.tar.gz',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (Shell(_INSTALL),)),
  ),
  impure_host_toolchain=True,
  synopsis='Game engine for high-performance cross-platform games',
  home_page='https://www.defold.com',
  license='Defold License',
)
