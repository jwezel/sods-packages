# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds the Rust/Tauri application with cargo and npm and wraps it in
# an FHS environment; SODS has no npm build system and the unwrapped recipe's
# dependency graph exceeds the importer limit.  Use the official release
# package and expose the bundled binary as bin/unsloth-desktop.
_INSTALL = Text(r'''mkdir -p "$out" "$out/bin"
dpkg-deb -x "$src" "$out"
chmod -R u+w "$out"
ln -s ../usr/bin/unsloth-studio "$out/bin/unsloth-desktop"
if [ -f "$out/usr/share/applications/Unsloth.desktop" ]; then
  mkdir -p "$out/share/applications"
  sed -e 's|^Exec=unsloth-studio|Exec=unsloth-desktop|' \
    "$out/usr/share/applications/Unsloth.desktop" \
    > "$out/share/applications/unsloth-desktop.desktop"
fi
''')

nix_unsloth_desktop = package(
  name='unsloth-desktop',
  version='0.1.933-beta',
  source=origin(
    name='Unsloth-Desktop-Ubuntu.deb',
    sha256='1ncs51rk6iicbl902d6ldzm7vvw64d7vdzs5ydf0p54hw3n9cnnl',
    url=(
      'https://github.com/unslothai/unsloth/releases/download/'
      'v0.1.933-beta/Unsloth-Desktop-Ubuntu.deb'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (Shell(_INSTALL),))),
  impure_host_toolchain=True,
  synopsis='Desktop application for running and training AI models locally',
  home_page='https://unsloth.ai/',
  license='AGPL-3.0-only',
)
