# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs wraps the Canon UFR II driver in a source-less buildFHSEnv; the
# actual build recipe lives in a local `driver` derivation.  The upstream
# release tarball ships the same source and a prebuilt Debian package that the
# FHS wrapper distributes, so install the amd64 .deb directly instead of
# rebuilding the full GTK/cups dependency closure for the FHS environment.
_INSTALL = Shell(
  Text(
    r'''set -eu
work="$TMPDIR/canon-cups-ufr2"
rm -rf "$work"
mkdir -p "$work"
tar xzf "$src" -C "$work" \
  linux-UFRII-drv-v620-m17n/x64/Debian/cnrdrvcups-ufr2-uk_6.20-1.20_amd64.deb
dpkg-deb -x \
  "$work/linux-UFRII-drv-v620-m17n/x64/Debian/cnrdrvcups-ufr2-uk_6.20-1.20_amd64.deb" \
  "$out"
chmod -R u+w "$out"
find "$out" -type f -perm -u+s -exec chmod 755 {} +
ln -s usr/bin "$out/bin"
ln -s usr/lib "$out/lib"
ln -s usr/share "$out/share"'''
  )
)

nix_canon_cups_ufr2 = package(
  name='canon-cups-ufr2',
  version='6.20',
  source=origin(
    name='linux-UFRII-drv-v620-m17n-20.tar.gz',
    sha256='1fb2wsla55dgcy82d97nhv47q442n58pswcj8s24cv3f01l5l0p9',
    url='https://gdlp01.c-wss.com/gds/8/0100007658/47/linux-UFRII-drv-v620-m17n-20.tar.gz',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='CUPS Linux drivers for Canon printers (FHS runtime)',
  home_page='http://www.canon.com/',
  license='Unfree',
)
