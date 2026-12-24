# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import zstd
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs wraps an upstream Linux tarball in a buildFHSEnv with no top-level
# source, and SODS has no FHS environment builder.  Install the self-contained
# bundle (which vendors Qt and Python) with the layout its install.sh creates.
_INSTALL = Shell(
  Text(
    r'''mkdir -p "$out/share/anki" "$out/bin" "$out/share/pixmaps" \
  "$out/share/applications" "$out/share/man/man1"
zstd -dc "$src" | tar xf - --strip-components=1
cp -a app app_packages python anki anki.1 anki.desktop anki.png anki.xml \
  anki.xpm uninstall.sh README.md "$out/share/anki/"
chmod -R u+w "$out/share/anki"
ln -s "$out/share/anki/anki" "$out/bin/anki"
mv "$out/share/anki/anki.png" "$out/share/anki/anki.xpm" "$out/share/pixmaps/"
mv "$out/share/anki/anki.desktop" "$out/share/applications/"
mv "$out/share/anki/anki.1" "$out/share/man/man1/"'''
  )
)

nix_anki_bin = package(
  name='anki-bin',
  version='26.09.4',
  source=origin(
    name='anki-26.09.4-linux-x86_64.tar.zst',
    sha256='16kfq3pl9nxqifz417b72mvdyyxq8h7alcpnbvf7bz7vzkgnnjhz',
    url=(
      'https://github.com/ankitects/anki/releases/download/26.09.4/'
      'anki-26.09.4-linux-x86_64.tar.zst'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  native_inputs=(zstd,),
  impure_host_toolchain=True,
  synopsis='Spaced repetition flashcard program',
  home_page='https://apps.ankiweb.net',
  license='AGPL-3.0-or-later',
)
