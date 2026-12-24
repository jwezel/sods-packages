# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds cinnamon-gsettings-overrides with a source-less runCommand
# that copies the GSettings schema XML files from mint-artwork, bulky, muffin,
# nemo, xapp, cinnamon-desktop, cinnamon-session, cinnamon-settings-daemon,
# cinnamon, gnome-terminal, gsettings-desktop-schemas and gtk3, appends the
# Cinnamon defaults override and compiles the result with
# glib-compile-schemas.  The schema files live in those projects' upstream
# release archives, so fetch the archives directly instead of building the
# full desktop dependency closure.  The generated enum XML files are
# reproduced from the upstream headers the way glib-mkenums does.
_INSTALL = Shell(
  Text(
    r'''set -eu
schema_dir="$out/share/gsettings-schemas/nixos-gsettings-overrides/glib-2.0/schemas"
mkdir -p "$schema_dir"
work="$TMPDIR/cinnamon-gsettings-overrides"
rm -rf "$work"
mkdir -p "$work"

cinnamon_desktop=
cinnamon_session=
cinnamon_settings_daemon=
cinnamon=
nemo=
muffin=
xapp=
bulky=
gnome_terminal=
gsettings_desktop_schemas=
gtk=
mint_artwork=
while IFS='=' read -r name path; do
  case "$name" in
    cinnamon-desktop-source) cinnamon_desktop=$path ;;
    cinnamon-session-source) cinnamon_session=$path ;;
    cinnamon-settings-daemon-source) cinnamon_settings_daemon=$path ;;
    cinnamon-source) cinnamon=$path ;;
    nemo-source) nemo=$path ;;
    muffin-source) muffin=$path ;;
    xapp-source) xapp=$path ;;
    bulky-source) bulky=$path ;;
    gnome-terminal-source) gnome_terminal=$path ;;
    gsettings-desktop-schemas-source) gsettings_desktop_schemas=$path ;;
    gtk-source) gtk=$path ;;
    mint-artwork-source) mint_artwork=$path ;;
  esac
done <<EOF
${SODS_SOURCES:-}
EOF

for source in \
  "$cinnamon_desktop" \
  "$cinnamon_session" \
  "$cinnamon_settings_daemon" \
  "$cinnamon" \
  "$nemo" \
  "$muffin" \
  "$xapp" \
  "$bulky" \
  "$gnome_terminal" \
  "$gsettings_desktop_schemas" \
  "$gtk" \
  "$mint_artwork"
do
  if [ -z "$source" ] || [ ! -e "$source" ]; then
    echo "cinnamon-gsettings-overrides: missing source input" >&2
    exit 1
  fi
done

cat > "$work/mkenums.py" <<'PY'
import pathlib
import re
import sys


def strip_comments(text):
  text = re.sub(r'/\*.*?\*/', ' ', text, flags=re.S)
  return re.sub(r'//[^\n]*', ' ', text)


def parse_enums(text):
  out = []
  pattern = r'typedef\s+enum\b[^{]*\{(.*?)\}\s*([A-Za-z_]\w*)\s*;'
  for match in re.finditer(pattern, strip_comments(text), re.S):
    body, name = match.group(1), match.group(2)
    values = []
    flags = False
    following = 0
    for part in body.split(','):
      part = part.strip()
      if not part:
        continue
      if '=' in part:
        value_name, expression = (x.strip() for x in part.split('=', 1))
        if '<<' in expression:
          flags = True
        try:
          value = int(eval(expression))
        except Exception:
          value = following
      else:
        value_name, value = part, following
      following = value + 1
      values.append((value_name, value))
    out.append((name, 'flags' if flags else 'enum', values))
  return out


def value_nicks(values):
  names = [name for name, _ in values]
  prefix = names[0]
  for other in names[1:]:
    index = 0
    while index < len(prefix) and index < len(other) and prefix[index] == other[index]:
      index += 1
    prefix = prefix[:index]
  prefix = prefix[: prefix.rfind('_') + 1] if '_' in prefix else ''
  return [
    (
      (name[len(prefix):] if prefix and name.startswith(prefix) else name)
      .lower()
      .replace('_', '-'),
      value,
    )
    for name, value in values
  ]


out = sys.argv[1]
prefix = sys.argv[2]
quote = "'" if sys.argv[3] == 'single' else '"'
entries = []
for header in sys.argv[4:]:
  entries += parse_enums(pathlib.Path(header).read_text())
lines = ['<schemalist>']
for name, kind, values in entries:
  lines.append(f'  <{kind} id={quote}{prefix}{name}{quote}>')
  for nick, value in value_nicks(values):
    lines.append(f'    <value nick={quote}{nick}{quote} value={quote}{value}{quote}/>')
  lines.append(f'  </{kind}>')
lines.append('</schemalist>')
pathlib.Path(out).write_text('\n'.join(lines) + '\n')
PY

# cinnamon-desktop
for file in "$cinnamon_desktop"/schemas/*.gschema.xml.in; do
  target="$schema_dir/$(basename "${file%.in}")"
  sed \
    -e 's|@datadir@|/run/current-system/sw/share|g' \
    -e 's|/usr/share|/run/current-system/sw/share|g' \
    "$file" > "$target"
done
python3 "$work/mkenums.py" \
  "$schema_dir/org.cinnamon.desktop.enums.xml" \
  org.cinnamon.desktop. single \
  "$cinnamon_desktop/libcinnamon-desktop/cdesktop-enums.h" \
  "$cinnamon_desktop/libcinnamon-desktop/edid.h" \
  "$cinnamon_desktop/libcinnamon-desktop/gnome-desktop-thumbnail.h" \
  "$cinnamon_desktop/libcinnamon-desktop/gnome-rr.h"

# cinnamon-session
cp "$cinnamon_session/data/org.cinnamon.SessionManager.gschema.xml" "$schema_dir/"

# cinnamon-settings-daemon
for file in "$cinnamon_settings_daemon"/data/*.gschema.xml.in.in; do
  target="$schema_dir/$(basename "$file" .in.in)"
  sed 's|@GETTEXT_PACKAGE@|cinnamon-settings-daemon|g' "$file" > "$target"
done
python3 "$work/mkenums.py" \
  "$schema_dir/org.cinnamon.settings-daemon.enums.xml" \
  org.cinnamon.settings-daemon. single \
  "$cinnamon_settings_daemon/data/csd-enums.h"

# cinnamon
cp \
  "$cinnamon/data/org.cinnamon.gschema.xml" \
  "$cinnamon/data/org.cinnamon.gestures.gschema.xml" \
  "$schema_dir/"

# nemo
cp "$nemo/libnemo-private/org.nemo.gschema.xml" "$schema_dir/"

# muffin
for file in "$muffin"/data/*.gschema.xml.in; do
  target="$schema_dir/$(basename "${file%.in}")"
  sed \
    -e 's|@GETTEXT_DOMAIN@|muffin|g' \
    -e 's|@XWAYLAND_GRAB_DEFAULT_ACCESS_RULES@||g' \
    "$file" > "$target"
done

# xapp
cp "$xapp/schemas/org.x.apps.gschema.xml" "$schema_dir/"

# bulky
cp "$bulky/usr/share/glib-2.0/schemas/org.x.bulky.gschema.xml" "$schema_dir/"

# gnome-terminal
mkdir -p "$work/terminal"
tar xf "$gnome_terminal" -C "$work/terminal" \
  --wildcards --no-anchored 'src/org.gnome.Terminal.gschema.xml'
find "$work/terminal" -type f -name 'org.gnome.Terminal.gschema.xml' \
  -exec cp {} "$schema_dir/" \;

# gsettings-desktop-schemas
mkdir -p "$work/gsd"
tar xf "$gsettings_desktop_schemas" -C "$work/gsd"
for file in "$work"/gsd/*/schemas/*.gschema.xml.in; do
  target="$schema_dir/$(basename "${file%.in}")"
  sed 's|@datadir@|/run/current-system/sw/share|g' "$file" > "$target"
done
gdesktop_enums=$(find "$work/gsd" -type f -name 'gdesktop-enums.h' -print -quit)
python3 "$work/mkenums.py" \
  "$schema_dir/org.gnome.desktop.enums.xml" \
  org.gnome.desktop. double "$gdesktop_enums"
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

# gtk3
mkdir -p "$work/gtk"
tar xf "$gtk" -C "$work/gtk" --wildcards \
  'gtk-3.24.51/gtk/org.gtk.Settings.*.gschema.xml' \
  'gtk-3.24.51/demos/gtk-demo/org.gtk.Demo.gschema.xml' \
  'gtk-3.24.51/examples/application10/org.gtk.exampleapp.gschema.xml'
cp "$work"/gtk/gtk-3.24.51/gtk/org.gtk.Settings.*.gschema.xml "$schema_dir/"
cp "$work/gtk/gtk-3.24.51/demos/gtk-demo/org.gtk.Demo.gschema.xml" "$schema_dir/"
cp "$work/gtk/gtk-3.24.51/examples/application10/org.gtk.exampleapp.gschema.xml" "$schema_dir/"

# mint-artwork
mkdir -p "$work/mint"
tar xf "$mint_artwork" -C "$work/mint" \
  mint-artwork/usr/share/glib-2.0/schemas/mint-artwork.gschema.override
sed \
  -e 's|/usr/share|/run/current-system/sw/share|g' \
  -e 's|linuxmint-logo-ring-symbolic|cinnamon-symbolic|g' \
  "$work/mint/mint-artwork/usr/share/glib-2.0/schemas/mint-artwork.gschema.override" \
  > "$schema_dir/mint-artwork.gschema.override"

cat > "$schema_dir/nixos-defaults.gschema.override" <<'EOF'
# Use Fedora's default to make text readable and
# restore ununified menu.
# https://github.com/NixOS/nixpkgs/issues/200017
[org.gnome.Terminal.Legacy.Settings]
theme-variant='dark'
unified-menu=false
EOF

glib-compile-schemas --strict "$schema_dir"'''
  )
)

nix_cinnamon_gsettings_overrides = package(
  name='cinnamon-gsettings-overrides',
  version='0',
  sources=(
    origin(
      name='cinnamon-desktop-source',
      sha256='sha256-kNxVdPtCQtz4TSyCc6uKHmAGWm2nlWnLwC3Cm0E42Jc=',
      url=(
        'https://github.com/linuxmint/cinnamon-desktop/archive/'
        'refs/tags/6.4.2.tar.gz'
      ),
      recursive=True,
      directory=True,
    ),
    origin(
      name='cinnamon-session-source',
      sha256='sha256-zv1X1MLZBg+Bayd4hjsmrdXkFTRkH4kz7PJe6mFTBqc=',
      url=(
        'https://github.com/linuxmint/cinnamon-session/archive/'
        'refs/tags/6.4.2.tar.gz'
      ),
      recursive=True,
      directory=True,
    ),
    origin(
      name='cinnamon-settings-daemon-source',
      sha256='sha256-L7+OgymYoYBdprw66RW8tiGA7XGWjTBpDpXhli8Fjoo=',
      url=(
        'https://github.com/linuxmint/cinnamon-settings-daemon/archive/'
        'refs/tags/6.4.3.tar.gz'
      ),
      recursive=True,
      directory=True,
    ),
    origin(
      name='cinnamon-source',
      sha256='sha256-XGG5Qf6Kx1gvZITuuZWn1ggY4FNW/aEuBLbpWyxE2V8=',
      url=(
        'https://github.com/linuxmint/cinnamon/archive/refs/tags/'
        '6.4.13.tar.gz'
      ),
      recursive=True,
      directory=True,
    ),
    origin(
      name='nemo-source',
      sha256='sha256-9JfCBC5YjfQadF7KzPgZ1yPkiSjmuEO1tfMU2BmJES8=',
      url='https://github.com/linuxmint/nemo/archive/6.4.5.tar.gz',
      recursive=True,
      directory=True,
    ),
    origin(
      name='muffin-source',
      sha256='sha256-cGC1yGft3uEqefm2DvZrMaROoZKYd6LNY0IJ+58f6vs=',
      url='https://github.com/linuxmint/muffin/archive/6.4.1.tar.gz',
      recursive=True,
      directory=True,
    ),
    origin(
      name='xapp-source',
      sha256='sha256-jO1FyJfAg/kZExAS6gT0u15ans8cDsXfBE5V+w2fQXU=',
      url='https://github.com/linuxmint/xapp/archive/3.2.0.tar.gz',
      recursive=True,
      directory=True,
    ),
    origin(
      name='bulky-source',
      sha256='sha256-BHMCtvnz3Ua4pa3Pnh2PbxZ9a0vJOJ+Se2/DaPbUqQA=',
      url='https://github.com/linuxmint/bulky/archive/refs/tags/4.0.tar.gz',
      recursive=True,
      directory=True,
    ),
    origin(
      name='gnome-terminal-source',
      sha256='sha256-B+vHrxNRa+Wzd3f1INJkCzMSBiDpm7sF3upfgoD9ac4=',
      url=(
        'https://download.gnome.org/sources/gnome-terminal/3.58/'
        'gnome-terminal-3.58.0.tar.xz'
      ),
    ),
    origin(
      name='gsettings-desktop-schemas-source',
      sha256='sha256-d3p/g9XlqAdrm/gJyyQQGxsbqcIwI148PejhOWjtDmM=',
      url=(
        'https://download.gnome.org/sources/gsettings-desktop-schemas/49/'
        'gsettings-desktop-schemas-49.1.tar.xz'
      ),
    ),
    origin(
      name='gtk-source',
      sha256='sha256-ABOHfGvSPC2+Qq18cKBT0ORJvmZzZXTjeGfEnF+QWk8=',
      url='https://download.gnome.org/sources/gtk/3.24/gtk-3.24.51.tar.xz',
    ),
    origin(
      name='mint-artwork-source',
      sha256='sha256-zmVpy7T1AyVE5nwD0aZ//9kIFK2IYjl3rSq+9bcHPDE=',
      url=(
        'http://packages.linuxmint.com/pool/main/m/mint-artwork/'
        'mint-artwork_1.9.2.tar.xz'
      ),
      urls=(
        'https://web.archive.org/web/20250807131013/'
        'http://packages.linuxmint.com/pool/main/m/mint-artwork/'
        'mint-artwork_1.9.2.tar.xz',
      ),
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Cinnamon GSettings overrides for NixOS',
  home_page='https://github.com/linuxmint/cinnamon',
  license='GPL-2.0-or-later',
)
