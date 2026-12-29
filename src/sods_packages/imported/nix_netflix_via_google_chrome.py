# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_google_chrome import nix_google_chrome

# Nixpkgs' netflix is a source-less writeScriptBin/makeDesktopItem wrapper
# around google-chrome; the only fetchurl in the recipe is the desktop icon.
# Build the launcher script, desktop entry and icon directly.
_INSTALL = Shell(
  Text(
    r'''set -eu
chrome=$(printf '%s\n' "$SODS_INPUTS" | sed -n 's/^google-chrome=//p' | head -n 1)
if [ -z "$chrome" ]; then
  echo 'netflix-via-google-chrome: missing google-chrome input' >&2
  exit 1
fi
mkdir -p "$out/bin" "$out/share/applications" \
  "$out/share/icons/hicolor/256x256/apps"
cat > "$out/bin/netflix-via-google-chrome" <<EOF
#!/bin/sh
exec "$chrome/bin/google-chrome-stable" \\
  --app=https://netflix.com \\
  --no-first-run \\
  --no-default-browser-check \\
  --no-crash-upload \\
  "\$@"
EOF
chmod 755 "$out/bin/netflix-via-google-chrome"
install -m 644 "$src" \
  "$out/share/icons/hicolor/256x256/apps/netflix-via-google-chrome.png"
cat > "$out/share/applications/netflix-via-google-chrome.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=Netflix via Google Chrome
GenericName=A video streaming service providing films and TV series
Comment=Open Netflix in Google Chrome app mode
Exec=netflix-via-google-chrome
Icon=netflix-via-google-chrome
Categories=TV;AudioVideo;Network;
StartupNotify=true
Terminal=false
EOF'''
  )
)

nix_netflix_via_google_chrome = package(
  name='netflix-via-google-chrome',
  version='0',
  source=origin(
    name='netflix-via-google-chrome-0',
    sha256='12pdjpyiimppvi7nd4fjkpdxjlqb3z1yynd5msj0sg5fn2wgfhbk',
    url='https://assets.nflxext.com/us/ffe/siteui/common/icons/nficon2016.png',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(
    nix_google_chrome,
  ),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='Open Netflix in Google Chrome app mode',
  home_page='https://www.google.com/chrome/browser/',
  license='',
)
