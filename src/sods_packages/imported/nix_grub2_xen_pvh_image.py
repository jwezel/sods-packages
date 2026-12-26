# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_grub2_xen_pvh import nix_grub2_xen_pvh

# Nixpkgs defines grub2_pvhgrub_image as a source-less stdenv.mkDerivation
# (dontUnpack = true) whose buildPhase copies the two config files shipped in
# pkgs/by-name/gr/grub2_pvhgrub_image/configs and runs grub-mkimage against the
# grub2_xen_pvh modules.  Recreate the same image from the pinned Nixpkgs
# configs.
_GRUB_CFG = '''# The parentheses around ${root} here to match Grub's config file syntax
if search -s -f /boot/grub/grub.cfg ; then
        echo "Reading (${root})/boot/grub/grub.cfg"
\tconfigfile /boot/grub/grub.cfg
fi

if search -s -f /grub/grub.cfg ; then
\techo "Reading (${root})/grub/grub.cfg"
\tconfigfile /grub/grub.cfg
fi
'''

_GRUB_BOOTSTRAP_CFG = 'normal (memdisk)/grub.cfg\n'

_BUILD = Text(
  r'''set -eu
grub_xen_pvh=
while IFS='=' read -r name path; do
  case "$name" in
    grub2-xen-pvh) grub_xen_pvh=$path ;;
  esac
done <<EOF
${SODS_INPUTS:-}
EOF
if [ -z "$grub_xen_pvh" ]; then
  echo 'grub2_xen_pvh_image: missing grub2-xen-pvh input' >&2
  exit 1
fi
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
cat > grub.cfg <<'EOF'
''' + _GRUB_CFG + r'''EOF
cat > grub-bootstrap.cfg <<'EOF'
''' + _GRUB_BOOTSTRAP_CFG + r'''EOF
tar -cf memdisk.tar grub.cfg
set -- "$grub_xen_pvh"/lib/grub/i386-xen_pvh/*.mod
if [ ! -e "$1" ]; then
  echo 'grub2_xen_pvh_image: missing grub i386-xen_pvh modules' >&2
  exit 1
fi
"$grub_xen_pvh/bin/grub-mkimage" \
  -O i386-xen_pvh \
  -c grub-bootstrap.cfg \
  -m memdisk.tar \
  -o grub-i386-xen_pvh.bin \
  "$@"
mkdir -p "$out/lib/grub-xen_pvh"
cp grub-i386-xen_pvh.bin "$out/lib/grub-xen_pvh/"
'''
)

nix_grub2_xen_pvh_image = package(
  name='grub2_xen_pvh_image',
  version='0',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (Shell(_BUILD),))),
  needs_source_dir=False,
  inputs=(nix_grub2_xen_pvh,),
  impure_host_toolchain=True,
  synopsis='PvGrub2 image for booting PVH Xen guests',
  home_page='',
  license='',
)
