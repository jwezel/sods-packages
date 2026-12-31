# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import zlib
from sods.pkgs.buildsystems import GNU_ENVIRONMENT_SCRIPT, gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Shell
from sods_packages.imported.nix_curl import nix_curl
from sods_packages.imported.nix_libglvnd import nix_libglvnd
from sods_packages.imported.nix_openal_soft import nix_openal_soft
from sods_packages.imported.nix_openssl import nix_openssl
from sods_packages.imported.nix_perl import nix_perl
from sods_packages.imported.nix_sdl2 import nix_sdl2

# Nixpkgs' yquake2-ctf is a source-less wrapper that composes the yquake2
# engine with the ctf game module through buildEnv and writes makeWrapper
# launchers.  Build the mod from its upstream release and a compact engine
# (SDL2, minimal curl) so the package does not pull the full SDL3 graph.

# Keep the engine closure small: use the SDL2 and OpenAL packages already
# built for SODS and a curl without optional dependencies that are not built.
_curl_flags = tuple(
  Text(flag)
  for flag in (
    '--with-openssl',
    '--with-zlib',
    '--without-libpsl',
    '--without-libidn2',
    '--without-libssh2',
    '--without-libssh',
    '--without-nghttp2',
    '--without-ngtcp2',
    '--without-nghttp3',
    '--without-brotli',
    '--without-zstd',
    '--without-gssapi',
    '--disable-ldap',
    '--disable-ldaps',
    '--disable-rtsp',
    '--disable-dict',
    '--disable-telnet',
    '--disable-tftp',
    '--disable-pop3',
    '--disable-imap',
    '--disable-smtp',
    '--disable-gopher',
    '--disable-mqtt',
    '--disable-manual',
    '--disable-docs',
    '--disable-ares',
  )
)

_curl = nix_curl.override(
  outputs=('out',),
  inputs=(zlib, nix_openssl, nix_perl),
  configure_flags=_curl_flags,
)

_YQUAKE_PATCH = Shell(
  Text(
    r'''curl_path=$(printf '%s\n' "${SODS_INPUTS:-}" |
  sed -n 's/^curl=//p' | head -n 1)
openal_path=$(printf '%s\n' "${SODS_INPUTS:-}" |
  sed -n 's/^openal-soft=//p' | head -n 1)
sed -i "s|\"libcurl.so.3\", \"libcurl.so.4\"|\"$curl_path/lib/libcurl.so\", \"libcurl.so.3\", \"libcurl.so.4\"|" \
  src/client/curl/qcurl.c
sed -i "s|\"libopenal.so.1\"|\"$openal_path/lib/libopenal.so.1\"|" Makefile'''
  )
)

_YQUAKE_BUILD = Shell(
  Text(
    r'''make -j"${SODS_JOBS:-1}" \
  WITH_SDL3=no \
  WITH_OPENAL=yes \
  WITH_CURL=yes \
  WITH_SYSTEMWIDE=yes \
  "WITH_SYSTEMDIR=$out/share/games/quake2"'''
  )
)

_YQUAKE_INSTALL = Shell(
  Text(
    r'''mkdir -p "$out/bin" "$out/lib/yquake2" "$out/share/games/quake2/baseq2"
cp -r release/* "$out/lib/yquake2"
ln -s "$out/lib/yquake2/quake2" "$out/bin/yquake2"
ln -s "$out/lib/yquake2/q2ded" "$out/bin/yq2ded"
cp "$src/stuff/yq2.cfg" "$out/share/games/quake2/baseq2"
install -Dm644 stuff/icon/Quake2.png \
  "$out/share/icons/hicolor/512x512/apps/yamagi-quake2.png"'''
  )
)

_yquake2 = package(
  name='yquake2',
  version='8.70',
  source=origin(
    name='source',
    sha256='1q23362vzaickkas2x7n00h0am3nkm3g2w8zw3ywvi1l1f0y9hi6',
    url='https://github.com/yquake2/yquake2/archive/QUAKE2_8_70.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check')
  .replace('configure', (Shell(GNU_ENVIRONMENT_SCRIPT), _YQUAKE_PATCH))
  .replace('build', (_YQUAKE_BUILD,))
  .replace('install', (_YQUAKE_INSTALL,)),
  inputs=(
    nix_sdl2,
    nix_libglvnd,
    _curl,
    nix_openal_soft,
  ),
  impure_host_toolchain=True,
  synopsis='Yamagi Quake II client',
  home_page='https://www.yamagi.org/quake2/',
  license='GPL-2.0-or-later',
)

_BUILD = Shell(
  Text(
    'make -j"${SODS_JOBS:-1}" '
    'CFLAGS="-O2 -Wall -pipe -fomit-frame-pointer -std=gnu17"'
  )
)
_INSTALL = Shell(
  Text(
    r'''set -eu
yquake2_path=$(printf '%s\n' "${SODS_INPUTS:-}" |
  sed -n 's/^yquake2=//p' | head -n 1)
if [ -z "$yquake2_path" ]; then
  echo 'yquake2-ctf: yquake2 input is missing' >&2
  exit 1
fi
mkdir -p "$out"
cp -aL "$yquake2_path/." "$out/"
chmod -R u+w "$out"
mkdir -p "$out/lib/yquake2/ctf"
cp -a release/* "$out/lib/yquake2/ctf/"
mkdir -p "$out/bin"
cat > "$out/bin/yquake2-ctf" <<EOF
#!/bin/sh
exec "$out/lib/yquake2/quake2" +set game ctf "\$@"
EOF
cat > "$out/bin/yq2ded-ctf" <<EOF
#!/bin/sh
exec "$out/lib/yquake2/q2ded" +set game ctf "\$@"
EOF
chmod 755 "$out/bin/yquake2-ctf" "$out/bin/yq2ded-ctf"'''
  )
)

nix_yquake2_ctf = package(
  name='yquake2-ctf',
  version='8.70',
  source=origin(
    name='source',
    sha256='0cxyln6ll1c3xlr9x95a1s6fzpzi867a70pj211y4ix4y4byd1p2',
    url='https://github.com/yquake2/ctf/archive/CTF_1_13.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('bootstrap')
  .skip('check')
  .replace('build', (_BUILD,))
  .replace('install', (_INSTALL,)),
  inputs=(_yquake2, nix_sdl2, nix_openal_soft, _curl),
  impure_host_toolchain=True,
  synopsis="'Capture The Flag' for Yamagi Quake II",
  home_page='https://www.yamagi.org/quake2/',
  license='',
)
