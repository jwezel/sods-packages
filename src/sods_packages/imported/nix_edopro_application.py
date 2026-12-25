# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs' edopro is a source-less symlinkJoin of a writeShellApplication
# launcher and a generated desktop file; the compiled client is hidden in an
# internal derivation.  Upstream publishes the same 41.0.2 release as a
# self-contained Linux archive containing the EDOPro binary, libocgcore.so and
# all runtime assets, so install that release payload and reproduce the Nix
# launcher's first-run asset copy into XDG_DATA_HOME.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/bin" "$out/libexec/edopro" \
  "$out/share/applications" "$out/share/icons/hicolor/512x512/apps"
cp -a ./. "$out/libexec/edopro/"
chmod -R u+w "$out/libexec/edopro"
sed \
  -e '/^Path=/d' \
  -e 's|^Exec=.*|Exec=edopro|' \
  -e 's|^Icon=.*|Icon=edopro|' \
  -e 's|^StartupWMClass=.*|StartupWMClass=EDOPro|' \
  config/io.github.edo9300.EDOPro.desktop.in \
  > "$out/share/applications/io.github.edo9300.EDOPro.desktop"
install -Dm644 textures/AppIcon.png \
  "$out/share/icons/hicolor/512x512/apps/edopro.png"
cat > "$out/bin/edopro" <<EOF
#!/bin/sh
set -eu
version='41.0.2'
base="\${XDG_DATA_HOME:-\$HOME/.local/share}/edopro"
target="\$base/\$version"
if [ ! -d "\$target" ]; then
  mkdir -p "\$target"
  cp -r --no-preserve=all "$out/libexec/edopro/." "\$target/"
  chmod -R go-rwx "\$target"
fi
cd "\$target"
exec "\$target/EDOPro" -C "\$target" "\$@"
EOF
chmod 755 "$out/bin/edopro"'''
  )
)

nix_edopro_application = package(
  name='edopro-application',
  version='41.0.2',
  source=origin(
    name='ProjectIgnis-EDOPro-41.0.2-linux.tar.gz',
    sha256='sha256-cta4k6yxrdaFFfum0eshEzLODExBfA+oVPqcOpXG9uk=',
    url=(
      'https://github.com/ProjectIgnis/edopro-assets/releases/download/'
      '41.0.2/ProjectIgnis-EDOPro-41.0.2-linux.tar.gz'
    ),
    recursive=True,
    directory=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (_INSTALL,)),
  ),
  impure_host_toolchain=True,
  synopsis='Bleeding-edge automatic duel simulator, a fork of the YGOPro client',
  home_page='https://projectignis.github.io',
  license='AGPL-3.0-or-later',
)
