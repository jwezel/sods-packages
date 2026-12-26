# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_squashfs_tools import nix_squashfs_tools

# Nixpkgs wraps code-cursor in a source-less buildFHSEnv, and SODS has no FHS
# environment builder.  Install the upstream AppImage bundle with the same
# layout the plain cursor package uses.
_INSTALL = Text(r'''set -eu
input_path() {
  while IFS='=' read -r name path; do
    if [ "$name" = "$1" ]; then
      printf '%s\n' "$path"
      return 0
    fi
  done <<EOF
$SODS_INPUTS
EOF
  return 1
}
squashfs_path=$(input_path squashfs-tools)
if [ -z "$squashfs_path" ]; then
  echo "code-cursor-fhs: missing squashfs-tools input" >&2
  exit 1
fi
export PATH="$squashfs_path/bin:$PATH"
offset=$(LC_ALL=C readelf -h "$src" | awk 'NR==13{e_shoff=$5} NR==18{e_shentsize=$5} NR==19{e_shnum=$5} END{print e_shoff+e_shentsize*e_shnum}')
unsquashfs -q -no-xattrs -d extracted -o "$offset" "$src"
chmod -R u+w extracted
mkdir -p "$out/lib" "$out/bin" "$out/share/applications" "$out/share/pixmaps"
cp -r extracted/usr/share/cursor "$out/lib/cursor"
ln -s "$out/lib/cursor/bin/cursor" "$out/bin/cursor"
if [ -f "$out/lib/cursor/resources/app/resources/linux/code.png" ]; then
  cp "$out/lib/cursor/resources/app/resources/linux/code.png" "$out/share/pixmaps/cursor.png"
fi
if [ -f extracted/cursor.desktop ]; then
  cp extracted/cursor.desktop "$out/share/applications/cursor.desktop"
fi
''')

nix_code_cursor_fhs = package(
  name='code-cursor-fhs',
  version='3.27.22',
  source=origin(
    name='Cursor-3.27.22-x86_64.AppImage',
    sha256='03pq0amgv300hghfyachdpfxpas1l387j8rlbgfh28qrmqszxcjd',
    url='https://downloads.cursor.com/production/b1aa50cb6db84fd3e8c808259cb172ea73425c1f/linux/x64/Cursor-3.27.22-x86_64.AppImage',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (Shell(_INSTALL),))),
  inputs=(
    nix_squashfs_tools,
  ),
  impure_host_toolchain=True,
  synopsis='Wrapped variant of cursor which launches in an FHS compatible environment, should allow for easy usage of extensions without nix-specific modifications',
  home_page='https://cursor.com',
  license='',
)
