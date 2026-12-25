# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds Dyalog from its proprietary .deb with dpkg and a custom
# installPhase that copies the interpreter tree out of opt/mdyalog, wraps the
# launch scripts, and points dyalogscript at the store output.  Reproduce that
# layout directly from the upstream package.
_INSTALL = Shell(
  Text(
    r'''set -eu
unpacked="$TMPDIR/dyalog-unpacked"
mkdir -p "$unpacked"
dpkg-deb -x "$src" "$unpacked"
root="$unpacked/opt/mdyalog/20.0/64/unicode"
home="$out/lib/dyalog"
mkdir -p "$home/lib" "$home/ws" "$out/bin" \
  "$out/share/icons/hicolor/scalable/apps" "$out/share/applications"
cd "$root"
cp -r aplfmt aplkeys apltrans Experimental fonts Library PublicCACerts SALT \
  StartupSession "$home/"
cp aplkeys.sh default.dse dyalog dyalogc dyalog.rt dyalog.dcfg.template \
  dyalog.ver.dcfg.template languagebar.json mapl StartupSession.aplf "$home/"
cp lib/conga36_64.so lib/dyalog64.so lib/libconga36ssl64.so "$home/lib/"
cp ws/conga.dws ws/dfns.dws ws/isolate.dws ws/loaddata.dws ws/salt.dws \
  ws/sharpplot.dws ws/util.dws "$home/ws/"
install -Dm644 dyalog.svg -t "$out/share/icons/hicolor/scalable/apps"
install -Dm644 dyalog.desktop -t "$out/share/applications"
for exec in dyalog mapl; do
  printf '#!/bin/sh\nexec "%s/%s" "$@"\n' "$home" "$exec" > "$out/bin/$exec"
  chmod +x "$out/bin/$exec"
done
install -Dm755 scriptbin/dyalogscript "$out/bin/dyalogscript"
python3 - "$out/bin/dyalogscript" "$home" "$out/bin" <<'PY'
import sys

path, home, scriptdir = sys.argv[1:]
text = open(path, encoding='utf-8').read()
old_install = 'INSTALLDIR="/opt/mdyalog/20.0/64/unicode"'
old_script = ': ${SCRIPTDIR:=$INSTALLDIR}'
if old_install not in text or old_script not in text:
  raise SystemExit('dyalogscript: unexpected upstream script layout')
text = text.replace(old_install, f'INSTALLDIR="{home}"')
text = text.replace(old_script, f'SCRIPTDIR="{scriptdir}"')
with open(path, 'w', encoding='utf-8') as handle:
  handle.write(text)
PY
chmod -R u+w "$out"'''
  )
)

nix_dyalog = package(
  name='dyalog',
  version='20.0.53963',
  source=origin(
    name='linux_64_20.0.53963_unicode.x86_64.deb',
    sha256='sha256-4LjB/aHK40HecgZA7YUIoY/CaCnSoMOs9OoIhong8j4=',
    url='https://dyalog.com/uploads/php/download.dyalog.com/download.php?file=20.0/linux_64_20.0.53963_unicode.x86_64.deb',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Dyalog APL interpreter',
  home_page='https://www.dyalog.com',
  license='Dyalog License',
)
