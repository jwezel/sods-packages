# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds this package with a runCommand that copies the ssh-copy-id
# script and its man page out of the openssh build; there is no stand-alone
# upstream release.  Fetch the openssh tarball directly and install the
# contrib script and manual page instead of depending on the full openssh
# build.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/bin" "$out/share/man/man1" "$man/share/man/man1"
install -m 755 contrib/ssh-copy-id "$out/bin/ssh-copy-id"
install -m 644 contrib/ssh-copy-id.1 "$out/share/man/man1/ssh-copy-id.1"
install -m 644 contrib/ssh-copy-id.1 "$man/share/man/man1/ssh-copy-id.1"
'''
  )
)

nix_ssh_copy_id = package(
  name='ssh-copy-id',
  version='10.6p2',
  source=origin(
    name='openssh-10.6p2.tar.gz',
    sha256='0nwxwa53jj4jz793wxj02dkhkwqngxz19zzr7imz1whc15r4ir4s',
    url='https://ftp.openbsd.org/pub/OpenBSD/OpenSSH/portable/openssh-10.6p2.tar.gz',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (_INSTALL,)),
  ),
  outputs=('out', 'man'),
  impure_host_toolchain=True,
  synopsis='Tool to copy SSH public keys to a remote machine',
  home_page='https://www.openssh.com/',
  license='BSD-2-Clause',
)
