# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds eddie from source with buildDotnetModule, whose NuGet
# dependency graph has 619 packages (above the importer limit) and needs the
# .NET 10 SDK plus Mono/msbuild.  Upstream publishes the same 2.27.3 release as
# self-contained amd64 Debian packages for the CLI and UI, so install those
# release payloads and point the launchers, desktop file and polkit actions at
# the store output.
_INSTALL = Shell(
  Text(
    r'''set -eu
ui_deb=
cli_deb=
while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  case "$name" in
    eddie-ui_*.deb) ui_deb=$path ;;
    eddie-cli_*.deb) cli_deb=$path ;;
  esac
done <<EOF
${SODS_SOURCES:-}
EOF
if [ -z "$ui_deb" ] || [ -z "$cli_deb" ]; then
  echo 'eddie: missing eddie-ui or eddie-cli Debian package' >&2
  exit 1
fi
mkdir -p "$TMPDIR/ui" "$TMPDIR/cli" "$out/bin" "$out/lib" "$out/share"
dpkg-deb -x "$ui_deb" "$TMPDIR/ui"
dpkg-deb -x "$cli_deb" "$TMPDIR/cli"
cp -a "$TMPDIR/ui/usr/lib/eddie-ui" "$out/lib/"
cp -a "$TMPDIR/cli/usr/lib/eddie-cli" "$out/lib/"
cp -a "$TMPDIR/ui/usr/share/." "$out/share/"
cp -a "$TMPDIR/cli/usr/share/." "$out/share/"
chmod -R u+w "$out"
printf '#!/bin/sh\ncd "%s/lib/eddie-ui" || exit 1\nexec ./eddie-ui --path.resources="%s/share/eddie-ui" "$@"\n' \
  "$out" "$out" > "$out/bin/eddie-ui"
printf '#!/bin/sh\nexec "%s/lib/eddie-cli/eddie-cli" --path.resources="%s/share/eddie-cli" "$@"\n' \
  "$out" "$out" > "$out/bin/eddie-cli"
chmod 755 "$out/bin/eddie-ui" "$out/bin/eddie-cli"
for file in "$out/share/applications/"*.desktop \
  "$out/share/polkit-1/actions/"*.policy; do
  [ -f "$file" ] || continue
  sed -i "s#/usr/#$out/#g" "$file"
done'''
  )
)

nix_eddie = package(
  name='eddie',
  version='2.27.3',
  sources=(
    origin(
      name='eddie-ui_2.27.3_amd64.deb',
      sha256='sha256-OFex4ln0CVkckq9pao89fJA2vTQrKwirNz6YxyiEALk=',
      url=(
        'https://eddie.website/repository/apt/pool/main/e/eddie-ui/'
        'eddie-ui_2.27.3_amd64.deb'
      ),
    ),
    origin(
      name='eddie-cli_2.27.3_amd64.deb',
      sha256='sha256-alqt9SmFa/uAD7cRSU/b+xvjs2XkzFUnNN8QoZr2XsE=',
      url=(
        'https://eddie.website/repository/apt/pool/main/e/eddie-cli/'
        'eddie-cli_2.27.3_amd64.deb'
      ),
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis="AirVPN's OpenVPN and WireGuard wrapper",
  home_page='https://eddie.website',
  license='GPL-3.0-or-later',
)
