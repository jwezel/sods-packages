# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds ibm-plex as a symlinkJoin over one fetchzip per IBM Plex font
# family and installs each family with the installFonts setup hook.  The root
# derivation carries no source of its own, so fetch each family's official
# release archive directly and install the same font formats into share/fonts.
_INSTALL = Shell(
  Text(
    r'''set -eu
install_fonts() {
  extension=$1
  destination=$2
  while IFS='=' read -r name path; do
    [ -n "$name" ] || continue
    [ -d "$path" ] || continue
    find "$path" \
      \( -type d \( -name __MACOSX -o -name unhinted -o -name split \) -prune \) -o \
      \( -type f -iname "*.$extension" -print0 \) |
      xargs -0 -r install -m644 -D -t "$destination"
  done <<EOF
${SODS_SOURCES:-}
EOF
}
install_fonts ttf "$out/share/fonts/truetype"
install_fonts ttc "$out/share/fonts/truetype"
install_fonts otf "$out/share/fonts/opentype"
install_fonts otc "$out/share/fonts/opentype"
install_fonts pfa "$out/share/fonts/type1"
install_fonts pfb "$out/share/fonts/type1"
install_fonts pfm "$out/share/fonts/type1"
install_fonts afm "$out/share/fonts/type1"
install_fonts bdf "$out/share/fonts/misc"
install_fonts pcf "$out/share/fonts/misc"
install_fonts otb "$out/share/fonts/misc"
install_fonts pcf.gz "$out/share/fonts/misc"
install_fonts psf "$out/share/fonts/consolefonts"
install_fonts psfu "$out/share/fonts/consolefonts"'''
  )
)

nix_ibm_plex = package(
  name='ibm-plex',
  version='0-unstable-2026-11-18',
  sources=(
    origin(
      name='ibm-plex-math',
      sha256='sha256-dJA6uqxa/yb3eLY4l39NeP0yIl2NfrbaRpf6h0/F7Xc=',
      url='https://github.com/IBM/plex/releases/download/@ibm/plex-math@1.1.0/ibm-plex-math.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='ibm-plex-mono',
      sha256='sha256-GK9KStu5KQ5g5+IUwJq4L+a5gOwzsNXH80OOIbyvOnM=',
      url='https://github.com/IBM/plex/releases/download/%40ibm/plex-mono%402.5.0/ibm-plex-mono.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='ibm-plex-mono-variable',
      sha256='sha256-lvgkqijKYDpUUJF/YsFHesy8I4w+qhduObzM7m3xZas=',
      url='https://github.com/IBM/plex/releases/download/%40ibm/plex-mono-variable%401.0.0/plex-mono-variable.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='ibm-plex-sans',
      sha256='sha256-E8vHnrJvMmk3bl0FH/9HVV2mLH35AuDuS3kiWTjDdNw=',
      url='https://github.com/IBM/plex/releases/download/%40ibm/plex-sans%401.3.6/ibm-plex-sans.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='ibm-plex-sans-arabic',
      sha256='sha256-qi4k7kMLftIuq87idyxq46FOD6QYycdG6j3zJmu8mhI=',
      url='https://github.com/IBM/plex/releases/download/@ibm/plex-sans-arabic@1.1.0/ibm-plex-sans-arabic.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='ibm-plex-sans-condensed',
      sha256='sha256-DbMy5oZjPkjrGl3CMP2gH93ydvNIgJnxRzx3H8yAYTw=',
      url='https://github.com/IBM/plex/releases/download/%40ibm/plex-sans-condensed%402.3.1/ibm-plex-sans-condensed.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='ibm-plex-sans-devanagari',
      sha256='sha256-K57OVqcH5r9tZx8NFEoz1P3xpUooqpF7xxJzNmnObwE=',
      url='https://github.com/IBM/plex/releases/download/@ibm/plex-sans-devanagari@1.1.0/ibm-plex-sans-devanagari.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='ibm-plex-sans-hebrew',
      sha256='sha256-rTuBQYLI+6gEFTumCdaWpeoLzRoyFSmqWbXziq+UG6I=',
      url='https://github.com/IBM/plex/releases/download/@ibm/plex-sans-hebrew@1.1.0/ibm-plex-sans-hebrew.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='ibm-plex-sans-jp',
      sha256='sha256-2BbhqsutMXEoS2JoZjJprrElIpFa9lgvPaM65pnYdfs=',
      url='https://github.com/IBM/plex/releases/download/@ibm/plex-sans-jp@3.0.0/ibm-plex-sans-jp.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='ibm-plex-sans-kr',
      sha256='sha256-FsHxMvLlI4yylgG96DOZIdW2DYpk7I+c5QgkVIkNZIE=',
      url='https://github.com/IBM/plex/releases/download/@ibm/plex-sans-kr@1.1.0/ibm-plex-sans-kr.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='ibm-plex-sans-sc',
      sha256='sha256-Q3cEVlR/UkNZaGIhNMIdojId6fHmAsZdLwMsKq1zLRY=',
      url='https://github.com/IBM/plex/releases/download/@ibm/plex-sans-sc@1.1.0/ibm-plex-sans-sc.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='ibm-plex-sans-tc',
      sha256='sha256-kZvzSK6fEjfVMR4kxC4lxtD7GskqvJZx8BBJVT4T9MU=',
      url='https://github.com/IBM/plex/releases/download/@ibm/plex-sans-tc@1.1.1/ibm-plex-sans-tc.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='ibm-plex-sans-thai',
      sha256='sha256-JZVbvZdj+IfBthiqivOXHrvAUe392M9ECGsiJkm0saE=',
      url='https://github.com/IBM/plex/releases/download/@ibm/plex-sans-thai@1.1.0/ibm-plex-sans-thai.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='ibm-plex-sans-thai-looped',
      sha256='sha256-cry/Ctwt1bsrdbvWkJIYWLjsvV6a1lLFsT85znqERnw=',
      url='https://github.com/IBM/plex/releases/download/@ibm/plex-sans-thai-looped@1.1.0/ibm-plex-sans-thai-looped.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='ibm-plex-sans-variable',
      sha256='sha256-LKDQTrStJ9GdV2hZ0byBPHkfbD5MDgmzQjsIh+eCWIg=',
      url='https://github.com/IBM/plex/releases/download/%40ibm/plex-sans-condensed%400.3.1/ibm-plex-sans-variable.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='ibm-plex-serif',
      sha256='sha256-PO9KxV4K3a7fB4fR/i7LSf0mhK4I2eUDMsbSYWDQcb4=',
      url='https://github.com/IBM/plex/releases/download/@ibm/plex-serif@2.0.0/ibm-plex-serif.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='ibm-plex-serif-variable',
      sha256='sha256-xhjmeIMT7FAFhfR8fekAxzQEl1hOtPdQ6qsVpnZN6Xg=',
      url='https://github.com/IBM/plex/releases/download/@ibm/plex-serif-variable@2.0.0/plex-serif-variable.zip',
      recursive=True,
      directory=True,
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='IBM Plex Typeface',
  home_page='https://www.ibm.com/plex/',
  license='OFL-1.1',
)
