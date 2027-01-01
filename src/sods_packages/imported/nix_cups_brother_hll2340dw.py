# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs repackages Brother's proprietary i386 lpr and CUPS driver debs with
# absolute paths patched into the Perl filters.  The recipe has no ``src``
# attribute (both debs come from private fetchurl calls) and its dependency
# graph has 291 nodes, so install the two upstream debs directly instead.
_INSTALL = Shell(
  Text(
    r'''set -eu
lpr=
cups=
while IFS='=' read -r name path; do
  case "$name" in
    hll2340dlpr-3.2.0-1.i386.deb) lpr=$path ;;
    hll2340dcupswrapper-3.2.0-1.i386.deb) cups=$path ;;
  esac
done <<EOF
${SODS_SOURCES:-}
EOF
if [ -z "$lpr" ] || [ -z "$cups" ]; then
  echo 'cups-brother-hll2340dw: missing source debs' >&2
  exit 1
fi
mkdir -p "$out"
dpkg-deb -x "$cups" "$out"
dpkg-deb -x "$lpr" "$out"
chmod -R u+w "$out"

PRINTER_DIR=$out/opt/brother/Printers/HLL2340D
LPDDIR=$PRINTER_DIR/lpd
FILTER=$LPDDIR/filter_HLL2340D
WRAPPER=$PRINTER_DIR/cupswrapper/brother_lpdwrapper_HLL2340D
PAPER_CFG=$PRINTER_DIR/cupswrapper/paperconfigml1

# Mirror substituteInPlace on filter_HLL2340D: rewrite the /opt prefix, the
# Perl interpreter path, and the BR_PRT_PATH / PRINTER matches.
sed -i "s|/opt|$out/opt|g" "$FILTER"
perl_bin=$(command -v perl)
sed -i "s|/usr/bin/perl|$perl_bin|g" "$FILTER"
OUT="$PRINTER_DIR" perl -pi \
  -e 's/BR_PRT_PATH =~/BR_PRT_PATH = "$ENV{OUT}\/"; #/; s/PRINTER =~/PRINTER = "HLL2340D"; #/' \
  "$FILTER"

wrap_program() {
  program=$1
  mv "$program" "$program-wrapped"
  cat > "$program" <<WRAPPER
#!/bin/sh
exec "$program-wrapped" "\$@"
WRAPPER
  chmod 755 "$program"
}

wrap_program "$WRAPPER"
wrap_program "$PAPER_CFG"
wrap_program "$FILTER"

mkdir -p "$out/lib/cups/filter" "$out/share/cups/model"
ln -sf "$FILTER" "$out/lib/cups/filter/brother_lpdwrapper_HLL2340D"
ln -sf "$PRINTER_DIR/cupswrapper/brother-HLL2340D-cups-en.ppd" \
  "$out/share/cups/model/brother-HLL2340D-cups-en.ppd"'''
  )
)

nix_cups_brother_hll2340dw = package(
  name='cups-brother-hll2340dw',
  version='3.2.0-1',
  sources=(
    origin(
      name='hll2340dlpr-3.2.0-1.i386.deb',
      sha256='sha256-wK6YtJtGLNj770RVUPIXfOnYv2J8kE4YLaqMuvh4HlA=',
      url='https://download.brother.com/welcome/dlf101912/hll2340dlpr-3.2.0-1.i386.deb',
    ),
    origin(
      name='hll2340dcupswrapper-3.2.0-1.i386.deb',
      sha256='sha256-iqJKaoJeOk1bUXeMtG/mMDLsWnMaziL57ysP/MIDPMk=',
      url='https://download.brother.com/welcome/dlf101913/hll2340dcupswrapper-3.2.0-1.i386.deb',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  license_free=False,
  synopsis='Brother hl-l2340dw printer driver',
  home_page='http://www.brother.com/',
  license='LicenseRef-nixos-unfree',
  needs_source_dir=False,
)
