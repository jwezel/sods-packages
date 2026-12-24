# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds calibre from source with a dependency graph well above the
# importer limit (Qt, ffmpeg, ImageMagick, Python, ...).  Upstream also
# publishes a self-contained Linux release bundle with those components and
# their shared libraries, which the official installer unpacks under /opt.
_INSTALL = Shell(
  Text(
    r'''mkdir -p "$out/opt/calibre" "$out/bin"
tar xf "$src" -C "$out/opt/calibre"
chmod -R u+w "$out/opt/calibre"
for name in calibre calibre-complete calibre-customize calibre-debug \
  calibre-parallel calibre_postinstall calibre-server calibre-smtp calibredb \
  ebook-convert ebook-device ebook-edit ebook-meta ebook-polish ebook-viewer \
  fetch-ebook-metadata lrf2lrs lrfviewer lrs2lrf markdown-calibre web2disk; do
  if [ -x "$out/opt/calibre/$name" ]; then
    ln -s "$out/opt/calibre/$name" "$out/bin/$name"
  fi
done'''
  )
)

nix_calibre = package(
  name='calibre',
  version='9.17.0',
  source=origin(
    name='calibre-9.17.0-x86_64.txz',
    sha256='0lyy2vb4iq1s6p8wfrrvvijwmbz68bcvd21wh36lha28lq94aglm',
    url='https://download.calibre-ebook.com/9.17.0/calibre-9.17.0-x86_64.txz',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Comprehensive e-book software',
  home_page='https://calibre-ebook.com',
  license='GPL-3.0-or-later',
)
