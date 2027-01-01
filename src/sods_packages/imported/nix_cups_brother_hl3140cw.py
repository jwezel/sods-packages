# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs' ``cups-brother-hl3140cw`` recipe has no ``src`` attribute: its
# ``unpackPhase`` and ``installPhase`` reference three private fetchurl
# derivations directly (the GPL brcupsconfig source plus the i386 lpr and CUPS
# wrapper debs) and it patches the installed scripts in place.  Fetch the
# upstream files by URL and mirror the recipe with a trivial build phase.
_INSTALL = Shell(
  Text(
    r'''set -eu
lpr=
cups=
src=
while IFS='=' read -r name path; do
  case "$name" in
    hl3140cwlpr-1.1.2-1.i386.deb) lpr=$path ;;
    hl3140cwcupswrapper-1.1.4-0.i386.deb) cups=$path ;;
    hl3140cw_cupswrapper_GPL_source_1.1.4-0.tar.gz) src=$path ;;
  esac
done <<EOF
${SODS_SOURCES:-}
EOF
if [ -z "$lpr" ] || [ -z "$cups" ] || [ -z "$src" ]; then
  echo 'cups-brother-hl3140cw: missing source files' >&2
  exit 1
fi
mkdir -p "$out"
tar -xzf "$src"
srcdir=hl3140cw_cupswrapper_GPL_source_1.1.4-0
gcc -Wall "$srcdir/brcupsconfig/brcupsconfig.c" -o brcupsconfpt1

# lpr install
dpkg-deb -x "$lpr" "$out"
sed -i "s|/opt|$out/opt|g" \
  "$out/opt/brother/Printers/hl3140cw/lpd/filterhl3140cw"
sed -i "s|/opt|$out/opt|g" \
  "$out/opt/brother/Printers/hl3140cw/inf/setupPrintcapij"
sed -i '/GHOST_SCRIPT=/c\GHOST_SCRIPT=gs' \
  "$out/opt/brother/Printers/hl3140cw/lpd/psconvertij2"

wrap_program() {
  program=$1
  extra_path=$2
  mv "$program" "$program-wrapped"
  cat > "$program" <<WRAPPER
#!/bin/sh
export PATH="$extra_path:\$PATH"
exec "$program-wrapped" "\$@"
WRAPPER
  chmod 755 "$program"
}
wrap_program "$out/opt/brother/Printers/hl3140cw/lpd/psconvertij2" /usr/bin
wrap_program "$out/opt/brother/Printers/hl3140cw/lpd/filterhl3140cw" /usr/bin

# cupswrapper install
dpkg-deb -x "$cups" "$out"
sed -i "s|/opt|$out/opt|g" \
  "$out/opt/brother/Printers/hl3140cw/cupswrapper/cupswrapperhl3140cw"
mkdir -p "$out/lib/cups/filter"
ln -sf "$out/opt/brother/Printers/hl3140cw/cupswrapper/cupswrapperhl3140cw" \
  "$out/lib/cups/filter/cupswrapperhl3140cw"
ln -sf "$out/opt/brother/Printers/hl3140cw/cupswrapper/brother_hl3140cw_printer_en.ppd" \
  "$out/lib/cups/filter/brother_hl3140cw_printer_en.ppd"
cp -f brcupsconfpt1 "$out/opt/brother/Printers/hl3140cw/cupswrapper/"
ln -sf "$out/opt/brother/Printers/hl3140cw/cupswrapper/brcupsconfpt1" \
  "$out/lib/cups/filter/brcupsconfpt1"
ln -sf "$out/opt/brother/Printers/hl3140cw/lpd/filterhl3140cw" \
  "$out/lib/cups/filter/brother_lpdwrapper_hl3140cw"
wrap_program "$out/opt/brother/Printers/hl3140cw/cupswrapper/cupswrapperhl3140cw" /usr/bin'''
  )
)

nix_cups_brother_hl3140cw = package(
  name='cups-brother-hl3140cw',
  version='1.1.4-0',
  sources=(
    origin(
      name='hl3140cwlpr-1.1.2-1.i386.deb',
      sha256='sha256-YB85K1LtcID3G3gBgYI7uPar/QWRFGtFK6HyPiH5+GU=',
      url='https://support.brother.com/g/b/files/dlf/dlf007068/hl3140cwlpr-1.1.2-1.i386.deb',
    ),
    origin(
      name='hl3140cwcupswrapper-1.1.4-0.i386.deb',
      sha256='sha256-p2KBgoym7obGMDRnNXf63PXyTo7QAyE727a/R6es7W8=',
      url='https://download.brother.com/welcome/dlf007070/hl3140cwcupswrapper-1.1.4-0.i386.deb',
    ),
    origin(
      name='hl3140cw_cupswrapper_GPL_source_1.1.4-0.tar.gz',
      sha256='sha256-NAPXVZyqeI5vpg0MkWrq0mh6Za/eOTUxziartVcu6PI=',
      url='https://download.brother.com/welcome/dlf006740/hl3140cw_cupswrapper_GPL_source_1.1.4-0.tar.gz',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  license_free=False,
  synopsis='Brother hl3140cw printer driver',
  home_page='http://www.brother.com/',
  license='LicenseRef-nixos-unfree',
  needs_source_dir=False,
)
