# Manual SODS package for the Nix triage target.
# Nixpkgs' recipe has no source tarball: it fetches the geoip.dat and
# geosite.dat release assets directly and symlinks them into share/v2ray.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/share/v2ray"
printf '%s\n' "${SODS_SOURCES:-}" | while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  ln -sf "$path" "$out/share/v2ray/$name"
done'''
  )
)

nix_v2ray_rules_dat = package(
  name='v2ray-rules-dat',
  version='202612112204',
  sources=(
    origin(
      name='geoip.dat',
      sha256='sha256-UfLWXcZCczQjWwnhR3ljwIckHSXwwWu/nadE0fS1EBM=',
      url=(
        'https://github.com/Loyalsoldier/v2ray-rules-dat/releases/download/'
        '202612112204/geoip.dat'
      ),
    ),
    origin(
      name='geosite.dat',
      sha256='sha256-WTyLe8N5yo7r8Gj7Wyq+vhil5eUoOrEY4aB3530F9rA=',
      url=(
        'https://github.com/Loyalsoldier/v2ray-rules-dat/releases/download/'
        '202612112204/geosite.dat'
      ),
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Enhanced edition of V2Ray rules dat files',
  home_page='https://github.com/Loyalsoldier/v2ray-rules-dat',
  license='GPL-3.0-only',
)
