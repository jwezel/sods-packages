# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_virtio_win import nix_virtio_win
from sods_packages.imported.nix_pkg_7zz import nix_pkg_7zz

# Nixpkgs extracts the five fetchurl archives with p7zip's 7z (the MSI sources
# need the full 7zz) and lays the drivers out per architecture, copying
# vioserial from virtio-win.
_INSTALL = Shell(
  Text(
    r'''set -eu
source_path() {
  printf '%s\n' "${SODS_SOURCES:-}" | sed -n "s/^$1=//p" | head -n 1
}
input_path() {
  printf '%s\n' "${SODS_INPUTS:-}" | sed -n "s/^$1=//p" | head -n 1
}
usbdk_x86=$(source_path UsbDk_1.0.22_x86.msi)
usbdk_amd64=$(source_path UsbDk_1.0.22_x64.msi)
qxlwddm=$(source_path spice-qxl-wddm-dod-0.21.zip)
vdagent_x86=$(source_path vdagent-win-0.10.0-x86.zip)
vdagent_amd64=$(source_path vdagent-win-0.10.0-x64.zip)
virtio=$(input_path virtio-win)
for value in "$usbdk_x86" "$usbdk_amd64" "$qxlwddm" "$vdagent_x86" "$vdagent_amd64" "$virtio"; do
  if [ -z "$value" ]; then
    echo 'win-spice: missing source or input path' >&2
    exit 1
  fi
done
mkdir -p usbdk/x86 usbdk/amd64 vdagent/x86 vdagent/amd64 qxlwddm
(cd usbdk/x86 && 7zz x -y "$usbdk_x86")
(cd usbdk/amd64 && 7zz x -y "$usbdk_amd64")
(cd vdagent/x86 && 7zz x -y "$vdagent_x86"; mv vdagent-win-0.10.0-x86/* .; rm -r vdagent-win-0.10.0-x86)
(cd vdagent/amd64 && 7zz x -y "$vdagent_amd64"; mv vdagent-win-0.10.0-x64/* .; rm -r vdagent-win-0.10.0-x64)
(cd qxlwddm && 7zz x -y "$qxlwddm")
mkdir -p "$out/amd64/qxl" "$out/amd64/usbdk" "$out/amd64/vdagent" "$out/amd64/vioserial"
cp -a qxlwddm/w10/amd64/. "$out/amd64/qxl/"
cp -a usbdk/amd64/. "$out/amd64/usbdk/"
cp -a vdagent/amd64/. "$out/amd64/vdagent/"
cp -a "$virtio"/vioserial/w10/amd64/. "$out/amd64/vioserial/"
mkdir -p "$out/x86/qxl" "$out/x86/usbdk" "$out/x86/vdagent" "$out/x86/vioserial"
cp -a qxlwddm/w10/x86/. "$out/x86/qxl/"
cp -a usbdk/x86/. "$out/x86/usbdk/"
cp -a vdagent/x86/. "$out/x86/vdagent/"
cp -a "$virtio"/vioserial/w10/x86/. "$out/x86/vioserial/"'''
  )
)

nix_win_spice = package(
  name='win-spice',
  version='0.21',
  sources=(
    origin(
      name='UsbDk_1.0.22_x86.msi',
      sha256='1vr8kv37wz6p3xhawyhwxv0g7y89igkvx30zwmyvlgnkv3h5i317',
      url='https://www.spice-space.org/download/windows/UsbDk/UsbDk_1.0.22_x86.msi',
    ),
    origin(
      name='UsbDk_1.0.22_x64.msi',
      sha256='19b64jv6pfimd54y0pphbs1xh25z41bbblz64ih6ag71w6azdxli',
      url='https://www.spice-space.org/download/windows/UsbDk/UsbDk_1.0.22_x64.msi',
    ),
    origin(
      name='spice-qxl-wddm-dod-0.21.zip',
      sha256='0yjq54gxw3lcfghsfs4fzwipa9sgx5b1sn3fss6r5dm7pdvjp20q',
      url='https://www.spice-space.org/download/windows/qxl-wddm-dod/qxl-wddm-dod-0.21/spice-qxl-wddm-dod-0.21.zip',
    ),
    origin(
      name='vdagent-win-0.10.0-x86.zip',
      sha256='142c0lqsqry9dclji2225ppclkn13gbjl1j0pzx8fp6hgy4i02c1',
      url='https://www.spice-space.org/download/windows/vdagent/vdagent-win-0.10.0/vdagent-win-0.10.0-x86.zip',
    ),
    origin(
      name='vdagent-win-0.10.0-x64.zip',
      sha256='1x2wcvld531kv17a4ks7sh67nhzxzv7nkhpx391n5vj6d12i8g3i',
      url='https://www.spice-space.org/download/windows/vdagent/vdagent-win-0.10.0/vdagent-win-0.10.0-x64.zip',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  inputs=(
    nix_pkg_7zz,
    nix_virtio_win,
  ),
  impure_host_toolchain=True,
  synopsis='Windows SPICE Drivers',
  home_page='https://www.spice-space.org/',
  license='Apache-2.0',
)
