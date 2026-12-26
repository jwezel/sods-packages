# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_openjdk_bin_alda import nix_openjdk_bin_alda

# Nixpkgs installs the upstream jar plus an SVN checkout of the Linux desktop
# files.  SODS only fetches HTTP(S)/Git sources, so install the jar with a thin
# launcher built from the same upstream release and reuse the Java runtime
# already packaged for Alda.
_INSTALL = Shell(
  Text(
    r'''set -eu
java=
while IFS='=' read -r name path; do
  if [ "$name" = "openjdk-bin-alda" ]; then
    java=$path
  fi
done <<EOF
${SODS_INPUTS:-}
EOF
if [ -z "$java" ] || [ ! -x "$java/bin/java" ]; then
  echo "josm: missing openjdk-bin-alda input" >&2
  exit 1
fi
install -Dm644 "$src" "$out/share/josm/josm.jar"
mkdir -p "$out/bin"
cat > "$out/bin/josm" <<WRAPPER
#!/bin/sh
exec "$java/bin/java" --add-exports=java.base/sun.security.action=ALL-UNNAMED --add-exports=java.desktop/com.sun.imageio.plugins.jpeg=ALL-UNNAMED --add-exports=java.desktop/com.sun.imageio.spi=ALL-UNNAMED -Djosm.restart=true -Djava.net.useSystemProxies=true -jar "$out/share/josm/josm.jar" "\$@"
WRAPPER
chmod 755 "$out/bin/josm"'''
  )
)

nix_josm = package(
  name='josm',
  version='19700',
  source=origin(
    name='josm-snapshot-19700.jar',
    sha256='sha256-s196GTMma5MavZvs4H08LsSaJnr0ca6l5wsK0Jwt7kY=',
    url='https://josm.openstreetmap.de/download/josm-snapshot-19700.jar',
  ),
  needs_source_dir=False,
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_openjdk_bin_alda,),
  impure_host_toolchain=True,
  synopsis='Extensible editor for OpenStreetMap',
  home_page='https://josm.openstreetmap.de/',
  license='GPL-2.0-or-later',
)
