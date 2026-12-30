# Manual SODS package fix for virtio-win.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Shell
from sods_packages.imported.nix_libarchive import nix_libarchive
from sods_packages.imported.nix_attr import nix_attr
from sods_packages.imported.nix_acl import nix_acl

# Nixpkgs unpacks the ISO with bsdtar and copies the tree to $out; the generic
# unpack phase has no ISO handler.
_UNPACK = Shell(Text('bsdtar -xf "$src" -C .'))
_INSTALL = Shell(Text('mkdir -p "$out"\ncp -a ./. "$out/".'))

nix_virtio_win = package(
  name='virtio-win',
  version='0.1.302-1',
  source=origin(
    name='virtio-win.iso',
    sha256='17clcww216hgv0iaadswpi6qm5aqvxqwbzblwim5sjdd1pj7lgrh',
    url='https://fedorapeople.org/groups/virt/virtio-win/direct-downloads/archive-virtio/virtio-win-0.1.302-1/virtio-win.iso',
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('bootstrap')
  .skip('configure')
  .skip('build')
  .skip('check')
  .replace('unpack', (_UNPACK,))
  .replace('install', (_INSTALL,)),
  inputs=(
    nix_libarchive,
    nix_attr,
    nix_acl,
  ),
  impure_host_toolchain=True,
  synopsis='Windows VirtIO Drivers',
  home_page='https://docs.fedoraproject.org/en-US/quick-docs/creating-windows-virtual-machines-using-virtio-drivers/index.html',
  license='BSD-3-Clause',
)
