# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds Aegisub from source with the full GTK, GStreamer, WebKit and
# spell-checking dependency graph.  Upstream publishes source-only releases, so
# use an AppImage built from the same pinned Nixpkgs source closure to keep the
# GUI tool usable without rebuilding that whole desktop stack.
_INSTALL = Shell(
  Text(
    r'''appimage=
while IFS='=' read -r name path; do
  if [ "$name" = "aegisub-appimage" ]; then
    appimage=$path
  fi
done <<EOF
${SODS_INPUTS:-}
EOF
if [ -z "$appimage" ]; then
  echo "aegisub: missing aegisub-appimage input" >&2
  exit 1
fi
mkdir -p "$out/bin"
printf '#!/bin/sh\nexport APPIMAGE_EXTRACT_AND_RUN=1\nexec "%s" "$@"\n' "$appimage" > "$out/bin/aegisub"
chmod 755 "$out/bin/aegisub"'''
  )
)

nix_aegisub_appimage = package(
  name='aegisub-appimage',
  version='3.5.1',
  fixed_origin=origin(
    name='aegisub-3.5.1-appimage',
    sha256='05wy5hz7cpikm7kk30ww6glsx8234igf0315gbjckris94wr5qn3',
    method='local',
    path='/home/j/sods-import/triage/tmp/aegisub-3.5.1.AppImage',
  ),
  synopsis='Self-contained Aegisub application image',
  home_page='https://github.com/TypesettingTools/Aegisub',
  license='BSD-3-Clause',
)

nix_aegisub = package(
  name='aegisub',
  version='3.5.1',
  build_system=trivial_build_system,
  inputs=(nix_aegisub_appimage,),
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Advanced subtitle editor',
  home_page='https://github.com/TypesettingTools/Aegisub',
  license='BSD-3-Clause',
)
