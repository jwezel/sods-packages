# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import zlib
from sods.pkgs.buildsystems import (
  BUILD_SCRIPT,
  CONFIGURE_SCRIPT,
  GNU_ENVIRONMENT_SCRIPT,
  UNPACK_SCRIPT,
  trivial_build_system,
)
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_expat import nix_expat
from sods_packages.imported.nix_ffmpeg_min import nix_ffmpeg_min
from sods_packages.imported.nix_openssl import nix_openssl
from sods_packages.imported.nix_patchelf import nix_patchelf

# Nixpkgs fetches the MakeMKV OSS sources and the prebuilt console binary
# separately.  The dependency graph (Qt, Java, ...) is far above the importer
# limit, so build the headless MakeMKV libraries and console tool directly.
_UNPACK = Shell(
  Text(
    UNPACK_SCRIPT.value
    + r'''
bin_source=$(printf '%s\n' "${SODS_SOURCES:-}" |
  sed -n 's/^makemkv-bin-2\.1\.0\.tar\.gz=//p' | head -n 1)
if [ -z "$bin_source" ]; then
  echo 'makemkv: missing makemkv-bin archive' >&2
  exit 1
fi
mkdir -p .makemkv-bin
tar xf "$bin_source" -C .makemkv-bin'''
  )
)

_PATCH = Shell(
  Text(
    r'''set -eu
patch -p1 --forward --batch <<'PATCH'
diff --git a/Makefile.in b/Makefile.in
index 61c47fc..e08ffac 100644
--- a/Makefile.in
+++ b/Makefile.in
@@ -27,7 +27,7 @@ INSTALL=@INSTALL@
 OBJCOPY=@OBJCOPY@
 LD=@LD@
 BUILDINFO_ARCH_NAME=$(shell $(GCC) -dumpmachine)
-BUILDINFO_BUILD_DATE=$(shell date)
+BUILDINFO_BUILD_DATE=$(shell date -d @${SOURCE_DATE_EPOCH})
 
 top_srcdir ?= .
 INCF=-I$(top_srcdir)/
PATCH'''
  )
)

_INSTALL = Shell(
  Text(
    r'''set -eu
bin_root=.makemkv-bin/makemkv-bin-2.1.0
install -Dm755 -t "$out/bin" out/mmccextr out/mmgplsrv \
  "$bin_root/bin/amd64/makemkvcon"
install -Dm755 -t "$out/lib" out/libdriveio.so.0 \
  out/libmakemkv.so.1 out/libmmbd.so.0
install -Dm444 -t "$out/share/MakeMKV" "$bin_root"/src/share/*
rpath="$out/lib"
while IFS='=' read -r name path; do
  [ -n "$path" ] || continue
  for libdir in "$path/lib" "$path/lib64"; do
    [ -d "$libdir" ] || continue
    rpath="$rpath:$libdir"
  done
done <<EOF
${SODS_INPUTS:-}
EOF
for file in "$out/bin/makemkvcon" "$out/bin/mmccextr" "$out/bin/mmgplsrv" \
  "$out/lib/libdriveio.so.0" "$out/lib/libmakemkv.so.1" "$out/lib/libmmbd.so.0"; do
  patchelf --set-rpath "$rpath" "$file"
done'''
  )
)

nix_makemkv = package(
  name='makemkv',
  version='2.1.0',
  source=origin(
    name='makemkv-oss-2.1.0.tar.gz',
    sha256='sha256-NSEj5HAwskRYF5APRVOUCTXpc0kIMeW64Q3HJJA/MWE=',
    url='https://www.makemkv.com/download/makemkv-oss-2.1.0.tar.gz',
    urls=(
      'https://www.makemkv.com/download/old/makemkv-oss-2.1.0.tar.gz',
    ),
  ),
  sources=(
    origin(
      name='makemkv-bin-2.1.0.tar.gz',
      sha256='sha256-T4udI7ymchGT+vZb6IrPoCUTp6aDy03q+HzxcXDFG3k=',
      url='https://www.makemkv.com/download/makemkv-bin-2.1.0.tar.gz',
      urls=(
        'https://www.makemkv.com/download/old/makemkv-bin-2.1.0.tar.gz',
      ),
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (_UNPACK,)),
    Phase('patch', (_PATCH,)),
    Phase(
      'configure',
      (Shell(GNU_ENVIRONMENT_SCRIPT), Shell(CONFIGURE_SCRIPT)),
    ),
    Phase('build', (Shell(GNU_ENVIRONMENT_SCRIPT), Shell(BUILD_SCRIPT))),
    Phase('install', (_INSTALL,)),
  ),
  configure_flags=(
    Text('--disable-gui'),
    Text('--disable-qt5'),
  ),
  inputs=(
    nix_expat,
    nix_ffmpeg_min,
    nix_openssl,
    zlib,
  ),
  native_inputs=(nix_patchelf,),
  impure_host_toolchain=True,
  synopsis='Convert blu-ray and dvd to mkv',
  home_page='https://makemkv.com',
  license='Unfree OR LGPL-2.1',
)
