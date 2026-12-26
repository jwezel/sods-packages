# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import (
  UNPACK_SCRIPT,
  trivial_build_system,
)
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_perl import nix_perl

# Nixpkgs' gitweb is a buildEnv wrapper around ``${git}/share/gitweb`` with no
# source of its own.  Generate the same gitweb.cgi and static assets directly
# from the upstream Git release tarball instead of building the full git
# package, and point the script at the packaged Perl interpreter.
_INSTALL = Shell(
  Text(
    r'''set -eu
perl_path=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^perl=//p')
if [ -z "$perl_path" ]; then
  echo 'gitweb: missing perl input' >&2
  exit 1
fi
perl_bin="$perl_path/bin/perl"
version=2.56.1
mkdir -p "$out/static"
sed \
  -e "s|@PERL_PATH@|$perl_bin|" \
  -e 's|@JSMIN@||' \
  -e 's|@CSSMIN@||' \
  -e "s|@GIT_VERSION@|$version|" \
  -e 's|@GIT_BINDIR@|/usr/bin|' \
  -e 's|@GITWEB_CONFIG@|gitweb_config.perl|' \
  -e 's|@GITWEB_CONFIG_SYSTEM@|/etc/gitweb.conf|' \
  -e 's|@GITWEB_CONFIG_COMMON@|/etc/gitweb-common.conf|' \
  -e 's|@GITWEB_HOME_LINK_STR@|projects|' \
  -e 's|@GITWEB_SITENAME@||' \
  -e 's|@GITWEB_PROJECTROOT@|/pub/git|' \
  -e 's|@GITWEB_PROJECT_MAXDEPTH@|2007|' \
  -e 's|@GITWEB_EXPORT_OK@||' \
  -e 's|@GITWEB_STRICT_EXPORT@||' \
  -e 's|@GITWEB_BASE_URL@||' \
  -e 's|@GITWEB_LIST@||' \
  -e 's|@GITWEB_HOMETEXT@|indextext.html|' \
  -e 's|@GITWEB_CSS@|static/gitweb.css|' \
  -e 's|@GITWEB_LOGO@|static/git-logo.png|' \
  -e 's|@GITWEB_FAVICON@|static/git-favicon.png|' \
  -e 's|@GITWEB_JS@|static/gitweb.js|' \
  -e 's|@GITWEB_SITE_HTML_HEAD_STRING@||' \
  -e 's|@GITWEB_SITE_HEADER@||' \
  -e 's|@GITWEB_SITE_FOOTER@||' \
  -e 's|@HIGHLIGHT_BIN@|highlight|' \
  gitweb/GITWEB-BUILD-OPTIONS.in > gitweb/GITWEB-BUILD-OPTIONS
printf 'GIT_VERSION=%s\n' "$version" > gitweb/GIT-VERSION-FILE
sh gitweb/generate-gitweb-cgi.sh \
  gitweb/GITWEB-BUILD-OPTIONS gitweb/GIT-VERSION-FILE \
  gitweb/gitweb.perl "$out/gitweb.cgi"
sh gitweb/generate-gitweb-js.sh "$out/static/gitweb.js" \
  gitweb/static/js/lib/common-lib.js \
  gitweb/static/js/lib/datetime.js \
  gitweb/static/js/lib/cookies.js \
  gitweb/static/js/javascript-detection.js \
  gitweb/static/js/adjust-timezone.js \
  gitweb/static/js/blame_incremental.js
cp gitweb/static/gitweb.css "$out/static/gitweb.css"
cp gitweb/static/git-logo.png "$out/static/git-logo.png"
cp gitweb/static/git-favicon.png "$out/static/git-favicon.png"'''
  )
)

nix_gitweb = package(
  name='gitweb',
  version='2.56.1',
  source=origin(
    name='git-2.56.1.tar.xz',
    sha256='0zv09b9mqx2h7i3h05i8fvd8jfb455skwdj0qvhx56sb4s4vzc7h',
    url='https://www.kernel.org/pub/software/scm/git/git-2.56.1.tar.xz',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (_INSTALL,)),
  ),
  inputs=(nix_perl,),
  impure_host_toolchain=True,
  synopsis='Distributed version control system',
  home_page='https://git-scm.com/',
  license='GPL-2.0-only',
)
