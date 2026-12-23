# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds ActivityWatch from a monorepo checkout whose components use
# separate Python, Rust, and Node toolchains.  Upstream also publishes a
# self-contained Linux bundle with those components and their bundled
# libraries, which is what the desktop release installs.
_INSTALL = Shell(
  Text(
    r'''mkdir -p "$out/opt/activitywatch" "$out/bin" unpacked
python3 -m zipfile -e "$src" unpacked
cp -a unpacked/activitywatch/. "$out/opt/activitywatch/"
chmod -R u+w "$out/opt/activitywatch"
for spec in \
  "aw-qt:aw-qt" \
  "aw-awatcher:aw-awatcher" \
  "aw-notify:aw-notify/aw-notify" \
  "aw-server:aw-server/aw-server" \
  "aw-server-rust:aw-server-rust/aw-server-rust" \
  "aw-sync:aw-server-rust/aw-sync" \
  "aw-watcher-afk:aw-watcher-afk/aw-watcher-afk" \
  "aw-watcher-input:aw-watcher-input/aw-watcher-input" \
  "aw-watcher-window:aw-watcher-window/aw-watcher-window"; do
  name=${spec%%:*}
  target=${spec#*:}
  chmod 755 "$out/opt/activitywatch/$target"
  printf '#!/bin/sh\n' > "$out/bin/$name"
  printf 'exec "%s" "$@"\n' "$out/opt/activitywatch/$target" >> "$out/bin/$name"
  chmod 755 "$out/bin/$name"
done
install -D "$out/opt/activitywatch/aw-qt.desktop" \
  "$out/share/applications/aw-qt.desktop"
install -D "$out/opt/activitywatch/media/logo/logo.svg" \
  "$out/share/icons/hicolor/scalable/apps/activitywatch.svg"
install -D "$out/opt/activitywatch/media/logo/logo.png" \
  "$out/share/icons/hicolor/512x512/apps/activitywatch.png"
install -D "$out/opt/activitywatch/media/logo/logo-128.png" \
  "$out/share/icons/hicolor/128x128/apps/activitywatch.png"'''
  )
)

nix_activitywatch = package(
  name='activitywatch',
  version='0.14.2',
  source=origin(
    name='activitywatch-v0.14.2-linux-x86_64.zip',
    sha256='17mnr6ms5r0qqy2fsdfbbbs2vr1d67z1nn0ynncrdh1fx94vdvkv',
    url=(
      'https://github.com/ActivityWatch/activitywatch/releases/download/'
      'v0.14.2/activitywatch-v0.14.2-linux-x86_64.zip'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Best free and open-source automated time tracker',
  home_page='https://activitywatch.net/',
  license='MPL-2.0',
)
