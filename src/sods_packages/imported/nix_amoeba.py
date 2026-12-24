# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import GNU_ENVIRONMENT_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_amoeba_data import nix_amoeba_data
from sods_packages.imported.nix_amoeba_deps import nix_amoeba_deps

_INPUT_PATH = Text('''input_path() {
  printf '%s\\n' "$SODS_INPUTS" | sed -n "s/^$1=//p" | head -n 1
}''')

_UNPACK = Shell(
  Text(
    '''set -eu
debian=$(printf '%s\\n' "$SODS_SOURCES" | sed -n 's/^[^=]*=//p' | head -n 1)
if [ -z "$debian" ]; then
  echo 'amoeba: missing debian patch source' >&2
  exit 1
fi
tar xzf "$src" --strip-components=1
tar xJf "$debian" -C ..'''
  )
)

_PATCH = Shell(
  Text(
    r'''set -eu
'''
    + _INPUT_PATH.value
    + r'''
amoeba_data=$(input_path amoeba-data)
deps=$(input_path amoeba-deps)
if [ -z "$amoeba_data" ] || [ -z "$deps" ]; then
  echo 'amoeba: missing inputs' >&2
  exit 1
fi
for patchfile in ../debian/patches/*.diff; do
  patch -p1 --forward --batch < "$patchfile"
done
patch -p1 --forward --batch <<'PATCH'
diff --git a/image/png_image.cpp b/image/png_image.cpp
index 37875fc..1531d6f 100644
--- a/image/png_image.cpp
+++ b/image/png_image.cpp
@@ -4,6 +4,7 @@
 
 #include <stdio.h>
 #include <stdlib.h>
+#include <string.h>
 
 #include <png.h>
 #include "png_image.h"
PATCH
sed -i "s|/usr/share/amoeba|$amoeba_data/share/amoeba|g" packer/pakfile.cpp
sed -i \
  -e "s|libgdk-x11-2.0.so.0|$deps/lib/&|g" \
  -e "s|libgtk-x11-2.0.so.0|$deps/lib/&|g" \
  main/linux-config/linux-config.cpp'''
  )
)

_BUILD = Shell(
  Text(
    r'''set -eu
'''
    + _INPUT_PATH.value
    + r'''
deps=$(input_path amoeba-deps)
if [ -z "$deps" ]; then
  echo 'amoeba: missing amoeba-deps input' >&2
  exit 1
fi
export CPATH="$deps/include/x86_64-linux-gnu:$deps/include/libpng16${CPATH:+:$CPATH}"
export LIBRARY_PATH="$deps/lib${LIBRARY_PATH:+:$LIBRARY_PATH}"
export LD_LIBRARY_PATH="$deps/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export LDFLAGS="-Wl,-rpath,$deps/lib${LDFLAGS:+ $LDFLAGS}"
set --
while IFS= read -r flag; do
  if [ -n "$flag" ]; then set -- "$@" "$flag"; fi
done <<EOF
$SODS_MAKE_FLAGS
EOF
make -j${SODS_JOBS:-1} "$@"'''
  )
)

_INSTALL = Shell(
  Text(
    '''set -eu
mkdir -p "$out/bin" "$out/share/man/man1"
cp amoeba "$out/bin/amoeba"
cp ../debian/amoeba.1 "$out/share/man/man1/amoeba.1"'''
  )
)

nix_amoeba = package(
  name='amoeba',
  version='1.1',
  source=origin(
    name='amoeba_1.1.orig.tar.gz',
    sha256='1hyycw4r36ryka2gab9vzkgs8gq4gqhk08vn29cwak95w0rahgim',
    url='http://http.debian.net/debian/pool/contrib/a/amoeba/amoeba_1.1.orig.tar.gz',
  ),
  sources=(
    origin(
      name='amoeba_1.1-31.debian.tar.xz',
      sha256='0rxdm81j3phcqs1yw9gzb0g7ipfmnjfzb7dazw33jpngfrwxibqr',
      url='http://http.debian.net/debian/pool/contrib/a/amoeba/amoeba_1.1-31.debian.tar.xz',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (_UNPACK,)),
    Phase('patch', (_PATCH,)),
    Phase('build', (Shell(GNU_ENVIRONMENT_SCRIPT), _BUILD)),
    Phase('install', (_INSTALL,)),
  ),
  inputs=(
    nix_amoeba_data,
    nix_amoeba_deps,
  ),
  impure_host_toolchain=True,
  synopsis='Fast-paced, polished OpenGL demonstration by Excess',
  home_page='https://packages.qa.debian.org/a/amoeba.html',
  license='GPL-2.0-only',
)
