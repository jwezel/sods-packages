# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds budgie-gsettings-overrides with a source-less runCommand that
# copies the GSettings schema XML files from budgie-desktop,
# budgie-desktop-view, gsettings-desktop-schemas and mutter, appends the Budgie
# defaults override and compiles the result with glib-compile-schemas.  The
# schema files live in those projects' upstream release archives, so fetch the
# archives directly instead of building the full desktop dependency closure.
_INSTALL = Shell(
  Text(
    r'''set -eu
data_dir="$out/share/gsettings-schemas/nixos-gsettings-overrides"
schema_dir="$data_dir/glib-2.0/schemas"
mkdir -p "$schema_dir" "$out/share/backgrounds/nixos"
work="$TMPDIR/budgie-gsettings-overrides"
rm -rf "$work"
mkdir -p "$work"

budgie_desktop=
budgie_desktop_view=
gsettings_desktop_schemas=
mutter=
wallpaper_light=
wallpaper_dark=
while IFS='=' read -r name path; do
  case "$name" in
    budgie-desktop-source) budgie_desktop=$path ;;
    budgie-desktop-view-source) budgie_desktop_view=$path ;;
    gsettings-desktop-schemas-source) gsettings_desktop_schemas=$path ;;
    mutter-source) mutter=$path ;;
    wallpaper-light) wallpaper_light=$path ;;
    wallpaper-dark) wallpaper_dark=$path ;;
  esac
done <<EOF
${SODS_SOURCES:-}
EOF

for source in \
  "$budgie_desktop" \
  "$budgie_desktop_view" \
  "$gsettings_desktop_schemas" \
  "$mutter" \
  "$wallpaper_light" \
  "$wallpaper_dark"
do
  if [ -z "$source" ] || [ ! -e "$source" ]; then
    echo "budgie-gsettings-overrides: missing source input" >&2
    exit 1
  fi
done

find "$budgie_desktop" -type f -name '*.gschema.xml' \
  -exec cp {} "$schema_dir/" \;
find "$budgie_desktop" -type f -name '*.gschema.override' \
  -exec cp {} "$schema_dir/" \;
find "$budgie_desktop_view" -type f -name '*.gschema.xml' \
  -exec cp {} "$schema_dir/" \;

mkdir -p "$work/gsettings" "$work/mutter"
tar xf "$gsettings_desktop_schemas" -C "$work/gsettings" \
  --wildcards --no-anchored '*.gschema.xml.in' 'gdesktop-enums.h'
tar xf "$mutter" -C "$work/mutter" \
  --wildcards --no-anchored '*.gschema.xml.in'

find "$work/gsettings" -type f -name '*.gschema.xml.in' | while IFS= read -r file; do
  target="$schema_dir/$(basename "${file%.in}")"
  sed \
    -e 's|@datadir@|/usr/share|g' \
    -e 's|@GETTEXT_DOMAIN@||g' \
    "$file" > "$target"
done
find "$work/mutter" -type f -name '*.gschema.xml.in' | while IFS= read -r file; do
  target="$schema_dir/$(basename "${file%.in}")"
  sed \
    -e 's|@GETTEXT_DOMAIN@||g' \
    -e 's|@XWAYLAND_GRAB_DEFAULT_ACCESS_RULES@||g' \
    "$file" > "$target"
done

python3 - "$work/gsettings" "$schema_dir/org.gnome.desktop.enums.xml" <<'PY'
import os
import pathlib
import re
import sys

root = pathlib.Path(sys.argv[1])
header = next(root.rglob('gdesktop-enums.h')).read_text()
header = re.sub(r'/\*.*?\*/', '', header, flags=re.S)
header = re.sub(r'//[^\n]*', '', header)
lines = ['<schemalist>']
for match in re.finditer(
  r'typedef\s+enum\s*\{(.*?)\}\s*(\w+)\s*;', header, re.S
):
  body, type_name = match.group(1), match.group(2)
  values = []
  for item in body.split(','):
    item = item.strip()
    if not item:
      continue
    if '=' in item:
      key, value = (part.strip() for part in item.split('=', 1))
    else:
      key, value = item, str(len(values))
    values.append((key, value))
  names = [key for key, _ in values]
  prefix = os.path.commonprefix(names) if len(names) > 1 else ''
  if '_' in prefix:
    prefix = prefix[: prefix.rfind('_') + 1]
  else:
    prefix = ''
  lines.append(f'<enum id="org.gnome.desktop.{type_name}">')
  for key, value in values:
    nick = key[len(prefix) :] if prefix and key.startswith(prefix) else key
    nick = nick.lower().replace('_', '-')
    lines.append(f'    <value nick="{nick}" value="{value}"/>')
  lines.append('  </enum>')
lines.append('</schemalist>')
pathlib.Path(sys.argv[2]).write_text('\n'.join(lines) + '\n')
PY

cp "$wallpaper_light" "$out/share/backgrounds/nixos/nix-wallpaper-nineish.png"
cp "$wallpaper_dark" \
  "$out/share/backgrounds/nixos/nix-wallpaper-nineish-dark-gray.png"

light_uri="file://$out/share/backgrounds/nixos/nix-wallpaper-nineish.png"
dark_uri="file://$out/share/backgrounds/nixos/nix-wallpaper-nineish-dark-gray.png"

cat > "$schema_dir/zz-nixos-defaults.gschema.override" <<EOF
[org.gnome.desktop.background:Budgie]
picture-uri="${light_uri}"
picture-uri-dark="${dark_uri}"

[org.gnome.desktop.screensaver:Budgie]
picture-uri="${dark_uri}"

[org.gnome.desktop.interface:Budgie]
gtk-theme="Qogir"
icon-theme="Qogir"
cursor-theme="Qogir"
font-name="Noto Sans 10"
document-font-name="Noto Sans 10"
monospace-font-name="Hack 10"

[org.gnome.desktop.wm.preferences:Budgie]
titlebar-font="Noto Sans Bold 10"

[com.solus-project.budgie-menu:Budgie]
use-default-menu-icon=true

[com.solus-project.budgie-panel:Budgie]
dark-theme=false
builtin-theme=true

[com.solus-project.icon-tasklist:Budgie]
pinned-launchers=["nemo.desktop", "firefox.desktop", "vlc.desktop"]

[org.buddiesofbudgie.budgie-desktop-view:Budgie]
show=true
show-active-mounts=true
EOF

glib-compile-schemas --strict "$schema_dir"'''
  )
)

nix_budgie_gsettings_overrides = package(
  name='budgie-gsettings-overrides',
  version='0',
  sources=(
    origin(
      name='budgie-desktop-source',
      sha256='1sbqjnvqfabd4gq5kyz0fav0097wh4vhcw663m1xwmi80qf6961r',
      url=(
        'https://github.com/BuddiesOfBudgie/budgie-desktop/archive/'
        'refs/tags/v10.10.4.tar.gz'
      ),
      recursive=True,
      directory=True,
    ),
    origin(
      name='budgie-desktop-view-source',
      sha256='0mj89wwcb4mmj2hsq59r0s1yczjw3z9yxi12g62z0x84dmmpc4qd',
      url=(
        'https://github.com/BuddiesOfBudgie/budgie-desktop-view/archive/'
        'v10.10.3.tar.gz'
      ),
      recursive=True,
      directory=True,
    ),
    origin(
      name='gsettings-desktop-schemas-source',
      sha256='09i2clv2n5y20id3izvgb65mw5z9547c1qcan8jc69hxyajij90y',
      url=(
        'https://download.gnome.org/sources/gsettings-desktop-schemas/51/'
        'gsettings-desktop-schemas-51.0.tar.xz'
      ),
    ),
    origin(
      name='mutter-source',
      sha256='1ppgrs7cd1byz2lyyjwabp754273xd7k12gv312vkg0xj23isc8d',
      url='https://download.gnome.org/sources/mutter/51/mutter-51.1.tar.xz',
    ),
    origin(
      name='wallpaper-light',
      sha256='sha256-EMSD1XQLaqHs0NbLY0lS1oZ4rKznO+h9XOGDS121m9c=',
      url=(
        'https://raw.githubusercontent.com/NixOS/nixos-artwork/'
        'da01f68d21ddfdc9f1c6e520c2170871c81f1cf5/wallpapers/'
        'nix-wallpaper-nineish.png'
      ),
    ),
    origin(
      name='wallpaper-dark',
      sha256='sha256-nhIUtCy/Hb8UbuxXeL3l3FMausjQrnjTVi1B3GkL9B8=',
      url=(
        'https://raw.githubusercontent.com/NixOS/nixos-artwork/'
        'f07707cecfd89bc1459d5dad76a3a4c5315efba1/wallpapers/'
        'nix-wallpaper-nineish-dark-gray.png'
      ),
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Budgie GSettings overrides for NixOS',
  home_page='https://github.com/BuddiesOfBudgie/budgie-desktop',
  license='GPL-2.0-or-later',
)
