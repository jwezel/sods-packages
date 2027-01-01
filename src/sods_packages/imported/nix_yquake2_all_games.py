# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.core.values import Map
from sods.pkgs import zlib
from sods.pkgs.buildsystems import gnu_build_system, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_curl import nix_curl
from sods_packages.imported.nix_libglvnd import nix_libglvnd
from sods_packages.imported.nix_openal_soft import nix_openal_soft
from sods_packages.imported.nix_openssl import nix_openssl
from sods_packages.imported.nix_perl import nix_perl
from sods_packages.imported.nix_sdl2 import nix_sdl2

# Nixpkgs' yquake2-all-games (and its siblings) is a source-less wrapper that
# merges yquake2 with the three add-on game modules through buildEnv and
# writes makeWrapper launchers.  Recreate the game data packages from their
# real upstream sources and install the wrapper scripts directly.

_GAME_FLAGS = Map.of(
  CFLAGS=Text('-O2 -Wall -pipe -fomit-frame-pointer -std=gnu17'),
)


def _game_package(
  title: str, version: str, game_id: str, rev: str, sha256: str
):
  install = Shell(
    Text(
      'mkdir -p "$out/lib/yquake2/'
      + game_id
      + '"\n'
      + 'cp release/* "$out/lib/yquake2/'
      + game_id
      + '/"'
    )
  )
  phases = gnu_build_system.phases.skip('check').replace('install', (install,))
  return package(
    name=f'yquake2-{title}',
    version=version,
    source=origin(
      name='source',
      sha256=sha256,
      url=f'https://github.com/yquake2/{game_id}/archive/{rev}.tar.gz',
      recursive=True,
      directory=True,
    ),
    build_system=gnu_build_system,
    phases=phases,
    env=_GAME_FLAGS,
    impure_host_toolchain=True,
    synopsis=f"'{title}' for Yamagi Quake II",
    home_page='https://www.yamagi.org/quake2/',
    license='unfree',
  )


_game_ctf = _game_package(
  'ctf',
  '1.13',
  'ctf',
  'CTF_1_13',
  '0cxyln6ll1c3xlr9x95a1s6fzpzi867a70pj211y4ix4y4byd1p2',
)
_game_ground_zero = _game_package(
  'ground-zero',
  '2.16',
  'rogue',
  'ROGUE_2_16',
  '1w7qfhz208f7qqplwa1xhisvl1i90hpxnfl3d9zcikl4z9rsfslf',
)
_game_the_reckoning = _game_package(
  'the-reckoning',
  '2.17',
  'xatrix',
  'XATRIX_2_17',
  '010b0470bi1m6b7c0p8lr0jh34ynric03babg9rzwd7r0nqbrxmj',
)

# Keep the yquake2 closure small: use the SDL2 and OpenAL packages already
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
    '--without-librtmp',
    '--disable-ldap',
    '--disable-ldaps',
    '--disable-rtsp',
    '--disable-dict',
    '--disable-telnet',
    '--disable-tftp',
    '--disable-pop3',
    '--disable-imap',
    '--disable-smb',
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

_yquake2_phases = (
  gnu_build_system.phases.skip('check')
  .replace('configure', (_YQUAKE_PATCH,))
  .replace('build', (_YQUAKE_BUILD,))
  .replace('install', (_YQUAKE_INSTALL,))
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
  phases=_yquake2_phases,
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

_INSTALL = Shell(
  Text(
    r'''set -eu
env_dir="$out/libexec/yquake2-env"
mkdir -p "$env_dir" "$out/bin" "$out/share/icons/hicolor/512x512/apps"
for entry in $(printf '%s\n' "${SODS_INPUTS:-}"); do
  case "$entry" in
    yquake2=*|yquake2-ctf=*|yquake2-ground-zero=*|yquake2-the-reckoning=*)
      path=${entry#*=}
      cp -a "$path/." "$env_dir/"
      chmod -R u+w "$env_dir"
      ;;
  esac
done
rm -f "$env_dir/bin/yquake2" "$env_dir/bin/yq2ded"
ln -s "$env_dir/lib/yquake2/quake2" "$env_dir/bin/yquake2"
ln -s "$env_dir/lib/yquake2/q2ded" "$env_dir/bin/yq2ded"
for spec in ctf:ctf ground-zero:rogue the-reckoning:xatrix; do
  title=${spec%%:*}
  id=${spec#*:}
  for tool in yquake2 yq2ded; do
    cat > "$out/bin/$tool-$title" <<EOF
#!/bin/sh
exec "$env_dir/bin/$tool" +set game $id "\$@"
EOF
    chmod 755 "$out/bin/$tool-$title"
  done
done
cp -L "$env_dir/share/icons/hicolor/512x512/apps/yamagi-quake2.png" \
  "$out/share/icons/hicolor/512x512/apps/yamagi-quake2.png"'''
  )
)

nix_yquake2_all_games = package(
  name='yquake2-all-games',
  version='8.70',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  inputs=(
    _yquake2,
    _game_ctf,
    _game_ground_zero,
    _game_the_reckoning,
    nix_sdl2,
    nix_libglvnd,
    _curl,
    nix_openal_soft,
  ),
  impure_host_toolchain=True,
  synopsis='Yamagi Quake II with all add-on games',
  home_page='',
  license='',
)
