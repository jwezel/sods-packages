# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import zstd
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_gmp import nix_gmp

# Nixpkgs exposes `idris` as a `symlinkJoin` wrapper around the Haskell
# package from Hackage, so the wrapper itself has no source metadata.  Building
# the Hackage source requires a GHC/Cabal toolchain and the full Hackage
# dependency graph, which SODS does not provide as a package.  Upstream does
# not publish a Linux binary, so install the self-contained Fedora build of
# the same 1.3.4 release together with the compiled libraries and RTS archive
# from the Arch Linux package.
_EXTRACT = Shell(
  Text(
    r'''set -eu
python3 - "$src" "${SODS_SOURCES:-}" "$out" <<'PY'
import os
import shutil
import struct
import subprocess
import sys
import tarfile

src, extra, out = sys.argv[1], sys.argv[2], sys.argv[3]
extras = {}
for line in extra.splitlines():
  if '=' in line:
    name, path = line.split('=', 1)
    extras[name] = path


def write_entry(target, mode, content):
  os.makedirs(os.path.dirname(target), exist_ok=True)
  if mode & 0o170000 == 0o040000:
    os.makedirs(target, exist_ok=True)
  elif mode & 0o170000 == 0o120000:
    if os.path.lexists(target):
      os.unlink(target)
    os.symlink(content.decode('utf-8', 'surrogateescape'), target)
  else:
    if os.path.lexists(target):
      os.unlink(target)
    with open(target, 'wb') as handle:
      handle.write(content)
    os.chmod(target, mode & 0o777)


def extract_rpm(path, keep, root):
  data = open(path, 'rb').read()
  if data[:4] != b'\xed\xab\xee\xdb':
    raise SystemExit('idris: not an RPM package')

  def skip_header(offset):
    if data[offset : offset + 3] != b'\x8e\xad\xe8':
      raise SystemExit('idris: invalid RPM header')
    count, size = struct.unpack('>II', data[offset + 8 : offset + 16])
    return offset + 16 + count * 16 + size

  offset = skip_header(96)
  offset = (offset + 7) & ~7
  offset = skip_header(offset)
  archive = subprocess.run(
    ['zstd', '-dc'], input=data[offset:], stdout=subprocess.PIPE, check=True
  ).stdout
  position = 0
  while position + 110 <= len(archive):
    if archive[position : position + 6] != b'070701':
      raise SystemExit('idris: invalid cpio payload')
    fields = [
      int(archive[position + 6 + 8 * index : position + 14 + 8 * index], 16)
      for index in range(13)
    ]
    mode, filesize, namesize = fields[1], fields[6], fields[11]
    name_offset = position + 110
    name = archive[name_offset : name_offset + namesize - 1].decode(
      'utf-8', 'surrogateescape'
    )
    data_offset = (name_offset + namesize + 3) & ~3
    content = archive[data_offset : data_offset + filesize]
    position = (data_offset + filesize + 3) & ~3
    if name == 'TRAILER!!!':
      break
    clean = name[2:] if name.startswith('./') else name
    relative = keep(clean)
    if relative is None or not relative:
      continue
    write_entry(os.path.join(root, relative), mode, content)


extract_rpm(
  src,
  lambda name: name[len('usr/bin/') :] if name.startswith('usr/bin/') else None,
  os.path.join(out, 'libexec', 'idris'),
)

arch = extras.get('idris-1.3.4-69-x86_64.pkg.tar.zst')
if not arch:
  raise SystemExit('idris: missing Arch data source')
proc = subprocess.Popen(['zstd', '-dc', arch], stdout=subprocess.PIPE)
try:
  with tarfile.open(fileobj=proc.stdout, mode='r|') as tar:
    for member in tar:
      name = member.name
      prefix = 'usr/share/idris/'
      if not name.startswith(prefix):
        continue
      relative = name[len(prefix) :]
      if not relative:
        continue
      target = os.path.join(out, 'share', 'idris', relative)
      if member.isdir():
        os.makedirs(target, exist_ok=True)
      elif member.isfile():
        os.makedirs(os.path.dirname(target), exist_ok=True)
        handle = tar.extractfile(member)
        assert handle is not None
        with open(target, 'wb') as output:
          shutil.copyfileobj(handle, output)
        os.chmod(target, member.mode & 0o777)
      elif member.issym():
        os.makedirs(os.path.dirname(target), exist_ok=True)
        if os.path.lexists(target):
          os.unlink(target)
        os.symlink(member.linkname, target)
finally:
  proc.stdout.close()
  if proc.wait() != 0:
    raise SystemExit('idris: failed to unpack data package')
PY

mkdir -p "$out/bin"
gmp=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^gmp=//p' | head -n 1)
gmp_dev=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^gmp-dev=//p' | head -n 1)
if [ -z "$gmp" ]; then
  echo 'idris: missing gmp input' >&2
  exit 1
fi
gmp_dev=${gmp_dev:-$gmp}
for name in idris idris-codegen-c idris-codegen-javascript idris-codegen-node; do
  if [ ! -x "$out/libexec/idris/$name" ]; then
    echo "idris: missing $name binary" >&2
    exit 1
  fi
  cat > "$out/bin/$name" <<EOF
#!/bin/sh
export TARGET="$out/share/idris"
export CPATH="$gmp/include:$gmp_dev/include\${CPATH:+:\$CPATH}"
export LIBRARY_PATH="$gmp/lib:$gmp_dev/lib\${LIBRARY_PATH:+:\$LIBRARY_PATH}"
export LD_LIBRARY_PATH="$gmp/lib:$gmp_dev/lib\${LD_LIBRARY_PATH:+:\$LD_LIBRARY_PATH}"
if [ -n "\${IDRIS_CFLAGS:-}" ]; then
  export IDRIS_CFLAGS="\${IDRIS_CFLAGS} -Wl,-rpath,$gmp/lib"
else
  export IDRIS_CFLAGS="-Wl,-rpath,$gmp/lib"
fi
exec "$out/libexec/idris/$name" "\$@"
EOF
  chmod 755 "$out/bin/$name"
done'''
  )
)

nix_idris = package(
  name='idris',
  version='1.3.4',
  source=origin(
    name='idris-1.3.4-18.fc42.x86_64.rpm',
    sha256='0f37ff945xaxwcslxpjr0qn8b3piw2l7wi52c5ahazap22smgiba',
    url=(
      'https://dl.fedoraproject.org/pub/archive/fedora/linux/releases/42/'
      'Everything/x86_64/os/Packages/i/'
      'idris-1.3.4-18.fc42.x86_64.rpm'
    ),
  ),
  sources=(
    origin(
      name='idris-1.3.4-69-x86_64.pkg.tar.zst',
      sha256='1n73isr8vxli7q20q0hf5vbmram56spqnfycaha2jnrkaqjp0577',
      url=(
        'https://archive.archlinux.org/packages/i/idris/'
        'idris-1.3.4-69-x86_64.pkg.tar.zst'
      ),
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_EXTRACT,))),
  inputs=(nix_gmp,),
  native_inputs=(zstd,),
  impure_host_toolchain=True,
  synopsis='A dependently typed functional programming language',
  home_page='https://www.idris-lang.org/',
  license='BSD-3-Clause',
)
