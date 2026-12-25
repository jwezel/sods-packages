# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Shell

# Nixpkgs builds distccWrapper from distcc.links, a source-less runCommand
# that wraps distcc as the gcc/g++ compiler names, and then wraps that with
# cc-wrapper.  Build the upstream distcc release without its optional GUI,
# avahi, libiberty and pump-mode dependencies and install the same compiler
# wrapper scripts around the local distcc binary.
_INSTALL = Shell(
  Text(
    r'''set -eu
make install
mkdir -p "$out/bin"
for compiler in gcc g++; do
  cat > "$out/bin/$compiler" <<EOF
#!/bin/sh
exec "$out/bin/distcc" $compiler "\$@"
EOF
  chmod 755 "$out/bin/$compiler"
done
ln -s gcc "$out/bin/cc"
ln -s g++ "$out/bin/c++"'''
  )
)

nix_distcc_links_wrapper = package(
  name='distcc-links-wrapper',
  version='3.4',
  source=origin(
    name='distcc-3.4.tar.gz',
    sha256='0zdx6z6yal6952ks9njhavz26x6ywsn2x81k74lbz7ddkpdfv69b',
    url='https://github.com/distcc/distcc/releases/download/v3.4/distcc-3.4.tar.gz',
  ),
  build_system=gnu_build_system,
  configure_flags=(
    Text('--disable-Werror'),
    Text('--disable-pump-mode'),
    Text('--without-avahi'),
    Text('--without-gnome'),
    Text('--without-gtk'),
    Text('--with-included-popt'),
    Text('--without-libiberty'),
  ),
  phases=gnu_build_system.phases.skip('check').replace('install', (_INSTALL,)),
  impure_host_toolchain=True,
  synopsis='System C compiler (wrapper script)',
  home_page='http://distcc.org',
  license='GPL-2.0-only',
)
