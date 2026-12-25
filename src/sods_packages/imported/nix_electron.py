# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs `electron` builds Chromium from source through gclient2nix, which has
# no fetchable root source.  Use the official upstream release archive from
# `electron-bin` and expose the launcher instead.
_INSTALL = Text(r'''mkdir -p "$out/bin" "$out/libexec/electron"
python3 -m zipfile -e "$src" "$out/libexec/electron"
chmod 755 \
  "$out/libexec/electron/electron" \
  "$out/libexec/electron/chrome_crashpad_handler" \
  "$out/libexec/electron/chrome-sandbox"
chmod u-x "$out/libexec/electron"/*.so* 2>/dev/null || true
{
  printf '%s\n' '#!/bin/sh'
  printf '%s\n' 'exec "$(dirname "$0")/../libexec/electron/electron" "$@"'
} > "$out/bin/electron"
chmod 755 "$out/bin/electron"
''')

nix_electron = package(
  name='electron',
  version='45.4.1',
  source=origin(
    name='electron-v45.4.1-linux-x64.zip',
    sha256='0xdqc2jw23wfyds995zpkcyszibx5g6wb80f6m2f7mw7l33pgl71',
    url='https://github.com/electron/electron/releases/download/v45.4.1/electron-v45.4.1-linux-x64.zip',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (Shell(_INSTALL),))),
  impure_host_toolchain=True,
  synopsis='Cross platform desktop application shell',
  home_page='https://github.com/electron/electron',
  license='MIT',
)
