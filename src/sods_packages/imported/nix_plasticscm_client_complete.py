# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs exposes plasticscm-client-complete as a source-less buildEnv wrapper
# around the buildFHSEnv wrappers plasticscm-client-core and
# plasticscm-client-gui, which in turn wrap the upstream Debian packages.
# SODS has no FHS environment builder, so install both upstream .deb payloads
# directly and provide wrappers for the user-facing programs.
_INSTALL = Shell(
  Text(
    r'''set -eu
gui=$(printf '%s\n' "${SODS_SOURCES:-}" |
  sed -n 's/^[^=]*=//p' | head -n 1)
if [ -z "$gui" ]; then
  echo 'plasticscm-client-complete: missing gui deb source' >&2
  exit 1
fi
core_unpacked="$TMPDIR/core"
gui_unpacked="$TMPDIR/gui"
mkdir -p "$core_unpacked" "$gui_unpacked" "$out"
dpkg-deb -x "$src" "$core_unpacked"
dpkg-deb -x "$gui" "$gui_unpacked"
cp -a "$core_unpacked/." "$out/"
cp -a "$gui_unpacked/." "$out/"
rm -rf "$out/usr/share/doc"
chmod -R u+w "$out"
for link in "$out"/usr/bin/*; do
  [ -L "$link" ] || continue
  target=$(readlink "$link")
  case "$target" in
    /opt/*) ln -sfn "../..$target" "$link" ;;
  esac
done
mkdir -p "$out/bin"
ln -sf ../opt/plasticscm5/client/cm "$out/bin/cm"
ln -sf ../opt/plasticscm5/client/linplasticx "$out/bin/plasticgui"
ln -sf ../opt/plasticscm5/client/lingluonx "$out/bin/gluon"
ln -sf ../opt/plasticscm5/client/semanticmergetool \
  "$out/bin/semanticmergetool"
ln -sf ../opt/plasticscm5/client/gtkmergetool "$out/bin/gtkmergetool"'''
  )
)

nix_plasticscm_client_complete = package(
  name='plasticscm-client-complete',
  version='11.0.16.10371',
  source=origin(
    name='plasticscm-client-core_11.0.16.10371_amd64.deb',
    sha256='sha256-8nPLYHNiFltN5ImvOqEW1i84/z83c8xIHeH40YjSxSQ=',
    url=(
      'https://www.plasticscm.com/plasticrepo/stable/debian/amd64/'
      'plasticscm-client-core_11.0.16.10371_amd64.deb'
    ),
  ),
  sources=(
    origin(
      name='plasticscm-client-gui_11.0.16.10371_amd64.deb',
      sha256='sha256-KTm+KOlss4jsGoi2g8bX5xGVBhJ/35PIgiQDvVj5cUc=',
      url=(
        'https://www.plasticscm.com/plasticrepo/stable/debian/amd64/'
        'plasticscm-client-gui_11.0.16.10371_amd64.deb'
      ),
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  license_free=False,
  synopsis='SCM by Unity for game development',
  home_page='https://www.plasticscm.com',
  license='LicenseRef-nixos-unfree',
)
