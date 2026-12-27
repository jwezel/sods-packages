# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds mate-gsettings-overrides with a source-less runCommand that
# copies the GSettings schema XML files and overrides from
# gsettings-desktop-schemas and mate-wayland-session and compiles the result
# with glib-compile-schemas.  The schema files live in those projects'
# upstream release archives, so fetch the archives directly instead of
# building the full desktop dependency closure.  The generated enum XML file
# is reproduced from the upstream header the way glib-mkenums does.
_INSTALL = Shell(
  Text(
    r'''set -eu
data_dir="$out/share/gsettings-schemas/nixos-gsettings-overrides"
schema_dir="$data_dir/glib-2.0/schemas"
mkdir -p "$schema_dir"
work="$TMPDIR/mate-gsettings-overrides"
rm -rf "$work"
mkdir -p "$work"

gsettings_desktop_schemas=
mate_wayland_session=
while IFS='=' read -r name path; do
  case "$name" in
    gsettings-desktop-schemas-source) gsettings_desktop_schemas=$path ;;
    mate-wayland-session-source) mate_wayland_session=$path ;;
  esac
done <<EOF
${SODS_SOURCES:-}
EOF

for source in "$gsettings_desktop_schemas" "$mate_wayland_session"; do
  if [ -z "$source" ] || [ ! -e "$source" ]; then
    echo "mate-gsettings-overrides: missing source input" >&2
    exit 1
  fi
done

mkdir -p "$work/gsd"
tar xJf "$gsettings_desktop_schemas" -C "$work/gsd"
for file in "$work"/gsd/*/schemas/*.gschema.xml.in; do
  target="$schema_dir/$(basename "${file%.in}")"
  sed \
    -e 's|@datadir@|/run/current-system/sw/share|g' \
    "$file" > "$target"
done

cat > "$schema_dir/remove-backgrounds.gschema.override" <<'EOF'
# These paths are supposed to refer to gnome-backgrounds
# but since we do not use FHS, they are broken.
# And we do not want to hardcode the correct paths
# since then every GTK app would pull in gnome-backgrounds.
# Let's just override the broken paths so that people are not confused.
[org.gnome.desktop.background]
picture-uri=''
picture-uri-dark=''

[org.gnome.desktop.screensaver]
picture-uri=''
EOF

python3 - "$work/gsd" "$schema_dir/org.gnome.desktop.enums.xml" <<'PY'
import os
import pathlib
import re
import sys

root = pathlib.Path(sys.argv[1])
header = next(root.rglob('gdesktop-enums.h')).read_text()
header = re.sub(r'/\*.*?\*/', ' ', header, flags=re.S)
header = re.sub(r'//[^\n]*', ' ', header)
lines = ['<schemalist>']
pattern = r'typedef\s+enum\b[^{]*\{(.*?)\}\s*([A-Za-z_]\w*)\s*;'
for match in re.finditer(pattern, header, re.S):
  body, type_name = match.group(1), match.group(2)
  values = []
  following = 0
  for item in body.split(','):
    item = item.strip()
    if not item:
      continue
    if '=' in item:
      key, expression = (part.strip() for part in item.split('=', 1))
      try:
        value = int(eval(expression))
      except Exception:
        value = following
    else:
      key, value = item, following
    following = value + 1
    values.append((key, value))
  names = [key for key, _ in values]
  prefix = os.path.commonprefix(names) if len(names) > 1 else ''
  if '_' in prefix:
    prefix = prefix[: prefix.rfind('_') + 1]
  else:
    prefix = ''
  lines.append(f'<enum id="org.gnome.desktop.{type_name}">')
  for key, value in values:
    nick = key[len(prefix):] if prefix and key.startswith(prefix) else key
    nick = nick.lower().replace('_', '-')
    lines.append(f'    <value nick="{nick}" value="{value}"/>')
  lines.append('  </enum>')
lines.append('</schemalist>')
pathlib.Path(sys.argv[2]).write_text('\n'.join(lines) + '\n')
PY

cp "$mate_wayland_session/data/10_mate-wayland.gschema.override" "$schema_dir/"
chmod -R a+w "$data_dir"

glib-compile-schemas --strict "$schema_dir"'''
  )
)

nix_mate_gsettings_overrides = package(
  name='mate-gsettings-overrides',
  version='0',
  sources=(
    origin(
      name='gsettings-desktop-schemas-source',
      sha256='09i2clv2n5y20id3izvgb65mw5z9547c1qcan8jc69hxyajij90y',
      url=(
        'https://download.gnome.org/sources/gsettings-desktop-schemas/51/'
        'gsettings-desktop-schemas-51.0.tar.xz'
      ),
    ),
    origin(
      name='mate-wayland-session-source',
      sha256='1vyxc193y7hqx6xcyh68klmrkfqf7dhbc7zmnjbm3xdrwq1jcmcf',
      url=(
        'https://github.com/mate-desktop/mate-wayland-session/archive/'
        'v1.28.6.tar.gz'
      ),
      recursive=True,
      directory=True,
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='MATE GSettings overrides for NixOS',
  home_page='https://mate-desktop.org',
  license='GPL-2.0-or-later',
)
