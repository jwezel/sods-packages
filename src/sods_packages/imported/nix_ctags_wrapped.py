# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_ctags import nix_ctags

# Nixpkgs builds ctagsWrapped with writeTextFile: a source-less wrapper script
# that runs ctags with extra language definitions.  Recreate that launcher
# around the SODS ctags package.
_INSTALL = Shell(
  Text(
    r'''set -eu
ctags_path=$(printf '%s\n' "$SODS_INPUTS" | sed -n 's/^ctags=//p' | head -n 1)
[ -n "$ctags_path" ] || {
  echo 'ctags-wrapped: ctags input is missing' >&2
  exit 1
}
mkdir -p "$out/bin"
cat > "$out/bin/ctags-816-wrapped" <<'WRAPPER'
#!/bin/sh
exec "@CTAGS@/bin/ctags" --exclude=.svn --exclude=.hg --exclude=.git --exclude=_darcs --sort=yes --langdef=ActionScript --langmap=ActionScript:.as '--regex-ActionScript=/function[ \t]+([A-Za-z0-9_]+)[ \t]*\(/\1/f,function,functions/' '--regex-ActionScript=/function[ \t]+(set|get)[ \t]+([A-Za-z0-9_]+)[ \t]*\(/\2/p,property,properties/' '--regex-ActionScript=/interface[ \t]+[a-z0-9_.]*([A-Z][A-Za-z0-9_]+)/\1/i,interface,interfaces/' '--regex-ActionScript=/package[ \t]+([^ \t]*)/\1/p/' '--regex-ActionScript=/class[ \t]+[a-z0-9_.]*([A-Z][A-Za-z0-9_]+)/\1/c,class,classes/' --langmap=PHP:.php '--regex-PHP=/abstract class ([^ ]*)/\1/c/' '--regex-PHP=/interface ([^ ]*)/\1/i/' '--regex-PHP=/function[ \t]+([^ (]*)/\1/f/' '--regex-JavaScript=/([^ \t]{1,100})[ \t]*:[ \t]*function[ \t]*\(/\1/f/' --langdef=NIX --langmap=NIX:.nix '--regex-NIX=/([^ \t*]*)[ \t]*=/\1/f/' --langmap=RUBY:.rb '--regex-RUBY=/class ([^ ]*)/\1/c/' '--regex-RUBY=/^[ ]*module[ ]*([^ ]*)/\1/m/' "$@"
WRAPPER
sed -i "s|@CTAGS@|$ctags_path|g" "$out/bin/ctags-816-wrapped"
chmod 755 "$out/bin/ctags-816-wrapped"'''
  )
)

nix_ctags_wrapped = package(
  name='ctags-wrapped',
  version='816',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_ctags,),
  impure_host_toolchain=True,
  synopsis='Tool for fast source code browsing (exuberant ctags)',
  home_page='https://ctags.sourceforge.net/',
  license='GPL-2.0-or-later',
  needs_source_dir=False,
)
