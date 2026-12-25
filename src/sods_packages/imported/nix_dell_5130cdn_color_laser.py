# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds dell-530cdn with a runCommand that fetches the Dell RPM in a
# private fetchurl call and extracts usr/share/cups/model/Dell with rpm2cpio and
# cpio.  Fetch the upstream RPM directly and unpack its bzip2-compressed cpio
# payload with the host Python interpreter instead of pulling in rpm.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/share/ppd"
python3 - "$src" "$out" <<'PY'
import bz2
import gzip
import lzma
import os
import struct
import sys
import zlib

source, output = sys.argv[1], sys.argv[2]
data = open(source, 'rb').read()
if data[:4] != b'\xed\xab\xee\xdb':
  raise SystemExit('dell-5130cdn-color-laser: not an RPM package')


def skip_header(offset):
  if data[offset : offset + 3] != b'\x8e\xad\xe8':
    raise SystemExit('dell-5130cdn-color-laser: invalid RPM header')
  count, size = struct.unpack('>II', data[offset + 8 : offset + 16])
  return offset + 16 + count * 16 + size


offset = skip_header(96)
offset = (offset + 7) & ~7
offset = skip_header(offset)
payload = data[offset:]
for decompress in (
  bz2.decompress,
  lzma.decompress,
  gzip.decompress,
  zlib.decompress,
):
  try:
    archive = decompress(payload)
    break
  except Exception:
    continue
else:
  raise SystemExit('dell-5130cdn-color-laser: unsupported RPM payload')

position = 0
extracted = 0
while position + 110 <= len(archive):
  if archive[position : position + 6] != b'070701':
    raise SystemExit('dell-5130cdn-color-laser: invalid cpio payload')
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
  prefix = 'usr/share/cups/model/Dell/'
  if not clean.startswith(prefix):
    continue
  relative = clean[len(prefix) :]
  target = os.path.join(output, 'share', 'ppd', 'Dell', relative)
  if mode & 0o170000 == 0o040000:
    os.makedirs(target, exist_ok=True)
  else:
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, 'wb') as handle:
      handle.write(content)
    extracted += 1

if not extracted:
  raise SystemExit('dell-5130cdn-color-laser: no PPD files found')
PY'''
  )
)

nix_dell_5130cdn_color_laser = package(
  name='dell-5130cdn-color-laser',
  version='1.3-1',
  source=origin(
    name='Dell-5130cdn-Color-Laser-1.3-1.noarch.rpm',
    sha256='0pj32sj6jcdnpa5v75af0hnvx4z0ky0m1k2522cfdx4cb1r2lna9',
    url='http://downloads.dell.com/printer/Dell-5130cdn-Color-Laser-1.3-1.noarch.rpm',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Printer Driver for Dell 5130cdn Color Laser',
  home_page='',
  license='',
  needs_source_dir=False,
)
