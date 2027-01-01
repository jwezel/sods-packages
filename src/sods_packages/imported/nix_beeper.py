# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs wraps the upstream AppImage in an FHS environment built with
# appimageTools, so the recipe exposes no single fetchable Nix source.  Install
# the upstream AppImage directly and point a small launcher at it.  Beeper
# 4.2.985+ ships AppImages without the type-2 magic bytes, so restore them
# before installation.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/libexec/beeper" "$out/bin"
cp "$src" "$out/libexec/beeper/Beeper.AppImage"
chmod u+w "$out/libexec/beeper/Beeper.AppImage"
printf 'AI\002' | dd of="$out/libexec/beeper/Beeper.AppImage" bs=1 seek=8 conv=notrunc status=none
chmod 555 "$out/libexec/beeper/Beeper.AppImage"
printf '#!/bin/sh\nexport APPIMAGE_EXTRACT_AND_RUN=1\nexec "%s/libexec/beeper/Beeper.AppImage" "$@"\n' "$out" > "$out/bin/beeper"
chmod 755 "$out/bin/beeper"'''
  )
)

nix_beeper = package(
  name='beeper',
  version='4.3.418',
  source=origin(
    name='Beeper-4.3.418-x86_64.AppImage',
    sha256='sha256-OCjaU7srw9n8MkPP5+Jmzg45DewrYYPlT2jE5cbJEjY=',
    url=(
      'https://beeper-desktop.download.beeper.com/builds/'
      'Beeper-4.3.418-x86_64.AppImage'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  license_free=False,
  synopsis='Universal chat app',
  home_page='https://beeper.com',
  license='LicenseRef-nixos-unfree',
)
