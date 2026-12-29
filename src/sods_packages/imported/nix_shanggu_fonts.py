# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

from sods_packages.imported.nix_p7zip import nix_p7zip

# Nixpkgs fetches each font family as its own release archive, extracts it with
# p7zip, installs the TTC files into that family's output, and symlinks them
# from the default output.
_INSTALL = Shell(
  Text(
    r'''set -eu
work="$TMPDIR/extract"
mkdir -p "$out/share/fonts/truetype"
printf '%s\n' "${SODS_SOURCES:-}" | while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  case "$name" in
    ShangguMono*) target=$mono ;;
    ShangguRound*) target=$round ;;
    ShangguSans*) target=$sans ;;
    ShangguSerif*) target=$serif ;;
    *) echo "unexpected source: $name" >&2; exit 1 ;;
  esac
  directory="$work/$name"
  mkdir -p "$directory" "$target/share/fonts/truetype"
  7za x -y "-o$directory" "$path" >/dev/null
  install -m444 "$directory"/*.ttc "$target/share/fonts/truetype/"
done
for target in "$mono" "$round" "$sans" "$serif"; do
  ln -s "$target"/share/fonts/truetype/*.ttc "$out/share/fonts/truetype"
done'''
  )
)

nix_shanggu_fonts = package(
  name='shanggu-fonts',
  version='1.028',
  sources=(
    origin(
      name='ShangguMonoTTCs.7z',
      sha256='16fxh25famdqhrzzcfy5q7d0pmv3ch5ckxl473nbsfnn0r8h8221',
      url=(
        'https://github.com/GuiWonder/Shanggu/releases/download/1.028/'
        'ShangguMonoTTCs.7z'
      ),
    ),
    origin(
      name='ShangguRoundTTCs.7z',
      sha256='1xxjhix6fyw71gbf2npq93avpajqhngvshz81vzy4zc0kjsyfcwb',
      url=(
        'https://github.com/GuiWonder/Shanggu/releases/download/1.028/'
        'ShangguRoundTTCs.7z'
      ),
    ),
    origin(
      name='ShangguSansTTCs.7z',
      sha256='1k2xny1639f9q5144qqdi7y726ga9p5hwvlbjn1zmy7arcxlqkkb',
      url=(
        'https://github.com/GuiWonder/Shanggu/releases/download/1.028/'
        'ShangguSansTTCs.7z'
      ),
    ),
    origin(
      name='ShangguSerifTTCs.7z',
      sha256='1rn1jn8yps0qzw20kczfq65q0c7j1phfh4wzvrg2sf3y0g5clpq3',
      url=(
        'https://github.com/GuiWonder/Shanggu/releases/download/1.028/'
        'ShangguSerifTTCs.7z'
      ),
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  outputs=('out', 'mono', 'round', 'sans', 'serif'),
  native_inputs=(nix_p7zip,),
  impure_host_toolchain=True,
  synopsis='Heritage glyph (old glyph) font based on Siyuan',
  home_page='https://github.com/GuiWonder/Shanggu',
  license='OFL-1.1',
)
