# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Blueprint-compiler is a pure Python program that reads GObject
# introspection typelibs from the GTK 4 desktop stack.  Nixpkgs builds
# it against the full libadwaita and GTK closure; in SODS the Ubuntu
# package supplies the compiler and the gir packages supply only the
# typelib metadata it needs at compile time.

_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/bin" "$out/lib" "$out/lib/girepository-1.0"
unpacked="$TMPDIR/blueprint-compiler"
mkdir -p "$unpacked"
dpkg-deb -x "$src" "$unpacked"
cp -a "$unpacked/usr/lib/python3/dist-packages/blueprintcompiler" "$out/lib/"
cp -a "$unpacked/usr/bin/blueprint-compiler" "$out/lib/blueprint-compiler.py"
while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  target="$TMPDIR/$name"
  mkdir -p "$target"
  dpkg-deb -x "$path" "$target"
  if [ -d "$target/usr/lib/x86_64-linux-gnu/girepository-1.0" ]; then
    cp -a "$target/usr/lib/x86_64-linux-gnu/girepository-1.0/." \
      "$out/lib/girepository-1.0/"
  fi
done <<EOF
${SODS_SOURCES:-}
EOF
cat > "$out/bin/blueprint-compiler" <<'WRAPPER'
#!/bin/sh
root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
export GI_TYPELIB_PATH="$root/lib/girepository-1.0${GI_TYPELIB_PATH:+:$GI_TYPELIB_PATH}"
export PYTHONPATH="$root/lib${PYTHONPATH:+:$PYTHONPATH}"
exec /usr/bin/python3 "$root/lib/blueprint-compiler.py" "$@"
WRAPPER
chmod 755 "$out/bin/blueprint-compiler"'''
  )
)

_SOURCES = (
  (
    'gtk4-typelibs',
    '0dihv6slwp3pkaqhghx0qj765qmrfy28a1qn5rlwrbgb1zh03q7y',
    'https://archive.ubuntu.com/ubuntu/pool/main/g/gtk4/'
    + 'gir1.2-gtk-4.0_4.24.1+ds-1_amd64.deb',
  ),
  (
    'adw-typelibs',
    '043a40qj4zarz1cnmqfgjjpn3pajyk3zdb4yslhdp16020iin331',
    'https://archive.ubuntu.com/ubuntu/pool/main/liba/libadwaita-1/'
    + 'gir1.2-adw-1_1.10.0-0ubuntu2_amd64.deb',
  ),
  (
    'gtksource-typelibs',
    '01lndynxkxd64mzxpdbvslbr71xgig6jsmn7cxj0bgkabfyrp60y',
    'https://archive.ubuntu.com/ubuntu/pool/main/g/gtksourceview5/'
    + 'gir1.2-gtksource-5_5.22.1-1_amd64.deb',
  ),
  (
    'vte-typelibs',
    '0rm6w5m354dny85r7511y1p3rm6nlhkilfiq76686v5vl07zc0xd',
    'https://archive.ubuntu.com/ubuntu/pool/main/v/vte2.91/'
    + 'gir1.2-vte-3.91_0.84.3-2build1_amd64.deb',
  ),
  (
    'webkit-typelibs',
    '1604hniwmmp3g5wpwd4633zf949f2i10widfgxmk4d0v0slz24sg',
    'https://archive.ubuntu.com/ubuntu/pool/main/w/webkit2gtk/'
    + 'gir1.2-webkit-6.0_2.54.3-1ubuntu2_amd64.deb',
  ),
  (
    'graphene-typelibs',
    '169rq1ziq6i8ppwwhxd305z006d92s0lw9vlk9gg1w728q63siw3',
    'https://archive.ubuntu.com/ubuntu/pool/main/g/graphene/'
    + 'gir1.2-graphene-1.0_1.10.8-5build1_amd64.deb',
  ),
  (
    'soup-typelibs',
    '04p6p3fzmsxrs6gi4rlnsvmqw753ib4l3hxm9gz55j8315fc8i8b',
    'https://archive.ubuntu.com/ubuntu/pool/main/libs/libsoup3/'
    + 'gir1.2-soup-3.0_3.8.0-3_amd64.deb',
  ),
  (
    'gdkpixbuf-typelibs',
    '1l06hdgj3j1vm18xd6lc0lzf06sc6azybpjrciwxn280hv26vnpl',
    'https://archive.ubuntu.com/ubuntu/pool/main/g/gdk-pixbuf/'
    + 'gir1.2-gdkpixbuf-2.0_2.44.8+dfsg-1_amd64.deb',
  ),
  (
    'pango-typelibs',
    '13cijp7cfliz0xp4jnxp7n12s4y86jkli8z8qn2ng954sk1b70cr',
    'https://archive.ubuntu.com/ubuntu/pool/main/p/pango1.0/'
    + 'gir1.2-pango-1.0_1.58.2-1_amd64.deb',
  ),
  (
    'javascriptcore-typelibs',
    '15mjj8vr0fp4a6y8sadikvndd2x30lhfv4z5673inicyrdjlnbc8',
    'https://archive.ubuntu.com/ubuntu/pool/main/w/webkit2gtk/'
    + 'gir1.2-javascriptcoregtk-6.0_2.52.6-1ubuntu2_amd64.deb',
  ),
  (
    'atk-typelibs',
    '0870f5yh0gqidi8qh0a8a2cd0j48qik5vr51xxcxmxllk2j4l9qq',
    'https://archive.ubuntu.com/ubuntu/pool/main/a/at-spi2-core/'
    + 'gir1.2-atk-1.0_2.62.2-1_amd64.deb',
  ),
  (
    'harfbuzz-typelibs',
    '1ipz55168qqmld8zzj7iz9sil3iv2d2xxvqlb2l6hiq1bk8045z9',
    'https://archive.ubuntu.com/ubuntu/pool/main/h/harfbuzz/'
    + 'gir1.2-harfbuzz-0.0_12.3.2-2_amd64.deb',
  ),
  (
    'freedesktop-typelibs',
    '1j9p81ap29kndfm3adsxkd5x4j80chi0x41scclxd6swiks6qzh5',
    'https://archive.ubuntu.com/ubuntu/pool/main/g/gobject-introspection/'
    + 'gir1.2-freedesktop_1.86.0-8_amd64.deb',
  ),
)

nix_blueprint_compiler = package(
  name='blueprint-compiler',
  version='0.22.2',
  source=origin(
    name='blueprint-compiler_0.22.2-1_all.deb',
    sha256='18zyvnni8zcw9rc8igksz1kn4b73al0krlal8zci3vlyafldpxjw',
    url='https://archive.ubuntu.com/ubuntu/pool/main/b/blueprint-compiler/'
    + 'blueprint-compiler_0.22.2-1_all.deb',
  ),
  sources=tuple(
    origin(name=name, sha256=sha256, url=url)
    for name, sha256, url in _SOURCES
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Markup language for GTK user interface files',
  home_page='https://gitlab.gnome.org/GNOME/blueprint-compiler',
  license='LGPL-3.0-or-later',
)
