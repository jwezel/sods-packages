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
# graph has 290 nodes, so install the two upstream debs directly instead.
_INSTALL = Shell(
  Text(
    r'''set -eu
lpr=
cups=
while IFS='=' read -r name path; do
  case "$name" in
    hl2260dlpr-3.2.0-1.i386.deb) lpr=$path ;;
    hl2260dcupswrapper-3.2.0-1.i386.deb) cups=$path ;;
  esac
done <<EOF
${SODS_SOURCES:-}
EOF
if [ -z "$lpr" ] || [ -z "$cups" ]; then
  echo 'cups-brother-hl2260d: missing source debs' >&2
  exit 1
fi
mkdir -p "$out"
dpkg-deb -x "$cups" "$out"
dpkg-deb -x "$lpr" "$out"
chmod -R u+w "$out"

PRINTER_DIR=$out/opt/brother/Printers/HL2260D
LPDDIR=$PRINTER_DIR/lpd
WRAPPER=$PRINTER_DIR/cupswrapper/brother_lpdwrapper_HL2260D
PAPER_CFG=$PRINTER_DIR/cupswrapper/paperconfigml1

OUT="$PRINTER_DIR" perl -pi \
  -e 's/BR_PRT_PATH =~/BR_PRT_PATH = "$ENV{OUT}"; #/; s/PRINTER =~/PRINTER = "HL2260D"; #/' \
  "$LPDDIR/filter_HL2260D"
OUT="$PRINTER_DIR" perl -pi \
  -e 's/basedir =~/basedir = "$ENV{OUT}"; #/; s/PRINTER =~/PRINTER = "HL2260D"; #/; s/`cp /`cp -p /g; s/`mv /`cp -p /g; s/\$TEMPRC`/\$TEMPRC; chmod a+rw \$TEMPRC`/g' \
  "$WRAPPER"
OUT="$out/share/cups/model" perl -pi \
  -e 's{/etc/cups/ppd}{$ENV{OUT}}g' \
  "$PAPER_CFG"

mkdir -p "$out/share/cups/model" "$out/lib/cups/filter"
ln -sf "$PRINTER_DIR/cupswrapper/brother-HL2260D-cups-en.ppd" \
  "$out/share/cups/model/brother-HL2260D-cups-en.ppd"
mv "$LPDDIR/filter_HL2260D" "$LPDDIR/filter_HL2260D-wrapped"
cat > "$LPDDIR/filter_HL2260D" <<'EOF'
#!/bin/sh
exec "$(dirname "$0")/filter_HL2260D-wrapped" "$@"
EOF
chmod 755 "$LPDDIR/filter_HL2260D"
cat > "$out/lib/cups/filter/brother_lpdwrapper_HL2260D" <<'EOF'
#!/bin/sh
exec "$(dirname "$0")/../../../opt/brother/Printers/HL2260D/cupswrapper/brother_lpdwrapper_HL2260D" "$@"
EOF
chmod 755 "$out/lib/cups/filter/brother_lpdwrapper_HL2260D"'''
  )
)

nix_cups_brother_hl2260d = package(
  name='cups-brother-hl2260d',
  version='3.2.0-1',
  sources=(
    origin(
      name='hl2260dlpr-3.2.0-1.i386.deb',
      sha256='sha256-R+cM2SKc/MP6keo3PUrKXPC6a2dEQQdBunrpNtAHlH0=',
      url='https://download.brother.com/welcome/dlf102692/hl2260dlpr-3.2.0-1.i386.deb',
    ),
    origin(
      name='hl2260dcupswrapper-3.2.0-1.i386.deb',
      sha256='sha256-k6+ulZVoFTpEY6WJ9TO9Rzp2c4dwPqL3NY5/XYJpvOc=',
      url='https://download.brother.com/welcome/dlf102693/hl2260dcupswrapper-3.2.0-1.i386.deb',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  license_free=False,
  synopsis='Brother HL-2260D printer driver',
  home_page='http://www.brother.com/',
  license='LicenseRef-nixos-unfree',
  needs_source_dir=False,
)
