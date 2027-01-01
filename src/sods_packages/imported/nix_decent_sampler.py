# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_alsa_lib import nix_alsa_lib
from sods_packages.imported.nix_expat import nix_expat
from sods_packages.imported.nix_patchelf import nix_patchelf

# Nixpkgs wraps the prebuilt DecentSampler tarball in buildFHSEnv, so the
# recipe has no source on the wrapper itself.  The inner derivation fetches
# this release archive with fetchzip and relinks the bundled binaries against
# alsa-lib and expat.
_INSTALL = Shell(
  Text(
    r'''set -eu
install -Dm755 DecentSampler "$out/bin/decent-sampler"
install -Dm755 DecentSampler.so "$out/lib/vst/DecentSampler.so"
install -d "$out/lib/vst3"
cp -a DecentSampler.vst3 "$out/lib/vst3/"
alsa_lib=
expat=
while IFS='=' read -r name path; do
  case "$name" in
    alsa-lib) alsa_lib=$path ;;
    expat) expat=$path ;;
  esac
done <<EOF
$SODS_INPUTS
EOF
rpath=
for library in "$alsa_lib" "$expat"; do
  [ -n "$library" ] || continue
  [ -d "$library/lib" ] && rpath="${rpath:+$rpath:}$library/lib"
done
for file in "$out/bin/decent-sampler" \
  "$out/lib/vst/DecentSampler.so" \
  "$out/lib/vst3/DecentSampler.vst3/Contents/x86_64-linux/DecentSampler.so"; do
  patchelf --set-rpath "$rpath" "$file"
done
icon=
while IFS='=' read -r name path; do
  [ "$name" = "decent-sampler.png" ] && icon=$path
done <<EOF
${SODS_SOURCES:-}
EOF
if [ -n "$icon" ]; then
  install -Dm444 "$icon" \
    "$out/share/icons/hicolor/512x512/apps/decent-sampler.png"
fi
install -d "$out/share/applications"
cat > "$out/share/applications/decent-sampler.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=Decent Sampler
Comment=DecentSampler player
Exec=decent-sampler
Icon=decent-sampler
Categories=Audio;AudioVideo;
EOF'''
  )
)

nix_decent_sampler = package(
  name='decent-sampler',
  version='1.43.2',
  source=origin(
    name='source',
    sha256='sha256-XS+8jygluwc8Z6qR9Qkipges+chb+77TouG7+HA6v/I=',
    url=(
      'https://cdn.decentsamples.com/production/builds/ds/1.43.2/'
      'Decent_Sampler-1.43.2-Linux-Static-x86_64.tar.gz'
    ),
    recursive=True,
    directory=True,
  ),
  sources=(
    origin(
      name='decent-sampler.png',
      sha256='sha256-EXjaHrlXY0HU2EGTrActNbltIiqTLfdkFgP7FXoLzrM=',
      url=(
        'https://www.decentsamples.com/wp-content/uploads/2018/09/'
        'cropped-Favicon_512x512.png'
      ),
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (_INSTALL,)),
  ),
  inputs=(
    nix_alsa_lib,
    nix_expat,
    nix_patchelf,
  ),
  impure_host_toolchain=True,
  license_free=False,
  synopsis='Audio sample player',
  home_page='https://www.decentsamples.com/product/decent-sampler-plugin/',
  license='LicenseRef-nixos-unfree',
)
