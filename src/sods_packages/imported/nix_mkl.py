# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import xz
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs fetches the Intel oneAPI MKL components as RPMs and extracts them in
# the build phase without unpacking a ``src`` tarball, so the importer sees no
# source metadata.  Reproduce the same binary install directly from the RPM
# payloads: only the shared libraries, headers, CMake config, pkg-config files,
# and license are copied out, mirroring Nixpkgs' installPhase.
_EXTRACT = Shell(
  Text(
    r'''set -eu
python3 - "$src" "${SODS_SOURCES:-}" "$out" <<'PY'
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile

main_src, extra, out = sys.argv[1], sys.argv[2], sys.argv[3]
rpm_paths = [main_src]
for line in extra.splitlines():
  if '=' in line:
    name, path = line.split('=', 1)
    rpm_paths.append(path)

MKL = 'opt/intel/oneapi/mkl/2023.1.0/'
COMPILER_LIB = (
  'opt/intel/oneapi/compiler/2023.1.0/linux/compiler/lib/intel64_lin/'
)
TBB_LIB = 'opt/intel/oneapi/tbb/2021.9.0/lib/intel64/gcc4.8/'


def map_path(name):
  # Return (relative destination, transform_pkgconfig) or None.
  if name.startswith(MKL + 'include/'):
    return 'include/' + name[len(MKL + 'include/') :], False
  if name.startswith(MKL + 'lib/cmake/'):
    return 'lib/cmake/' + name[len(MKL + 'lib/cmake/') :], False
  if name == MKL + 'licensing/license.txt':
    return 'share/doc/mkl/license.txt', False
  if name.startswith(MKL + 'lib/intel64/'):
    base = name[len(MKL + 'lib/intel64/') :]
    if '/' not in base and '.so' in base:
      return 'lib/' + base, False
  if name.startswith(MKL + 'lib/pkgconfig/'):
    base = name[len(MKL + 'lib/pkgconfig/') :]
    if (
      '/' not in base
      and base.startswith('mkl')
      and base.endswith('.pc')
      and 'dynamic' in base
    ):
      return 'lib/pkgconfig/' + base, True
  if name.startswith(COMPILER_LIB):
    base = name[len(COMPILER_LIB) :]
    if '/' not in base and '.so' in base:
      return 'lib/' + base, False
  if name.startswith(TBB_LIB):
    base = name[len(TBB_LIB) :]
    if '/' not in base and '.so' in base:
      return 'lib/' + base, False
  return None


def read_exact(stream, size):
  chunks = []
  remaining = size
  while remaining > 0:
    chunk = stream.read(min(remaining, 1 << 20))
    if not chunk:
      raise SystemExit('mkl: truncated RPM payload')
    chunks.append(chunk)
    remaining -= len(chunk)
  return b''.join(chunks)


def skip_exact(stream, size):
  remaining = size
  while remaining > 0:
    chunk = stream.read(min(remaining, 1 << 20))
    if not chunk:
      raise SystemExit('mkl: truncated RPM payload')
    remaining -= len(chunk)


def transform_pkgconfig(text):
  text = text.replace('${MKLROOT}', out)
  text = text.replace('lib/intel64', 'lib')
  text = text.replace('../compiler/lib', 'lib')
  return re.sub(r'(?m)^prefix=.*$', lambda match: 'prefix=' + out, text)


def write_target(target, mode, content):
  os.makedirs(os.path.dirname(target), exist_ok=True)
  if os.path.lexists(target):
    os.unlink(target)
  with open(target, 'wb') as handle:
    handle.write(content)
  os.chmod(target, mode & 0o777)


def extract_rpm(path):
  with open(path, 'rb') as handle:
    handle.seek(96)
    header = handle.read(16)
    if header[:3] != b'\x8e\xad\xe8':
      raise SystemExit(f'mkl: invalid RPM signature header: {path}')
    count, size = struct.unpack('>II', header[8:16])
    offset = 96 + 16 + count * 16 + size
    offset = (offset + 7) & ~7
    handle.seek(offset)
    header = handle.read(16)
    if header[:3] != b'\x8e\xad\xe8':
      raise SystemExit(f'mkl: invalid RPM header: {path}')
    count, size = struct.unpack('>II', header[8:16])
    offset = offset + 16 + count * 16 + size
    handle.seek(offset)
    with tempfile.NamedTemporaryFile(delete=False) as payload:
      temp_name = payload.name
      shutil.copyfileobj(handle, payload)
  try:
    proc = subprocess.Popen(['xz', '-dc', temp_name], stdout=subprocess.PIPE)
    try:
      while True:
        header = read_exact(proc.stdout, 110)
        if header[:6] != b'070701':
          raise SystemExit(f'mkl: invalid cpio payload in {path}')
        fields = [
          int(header[6 + 8 * index : 14 + 8 * index], 16) for index in range(13)
        ]
        mode, filesize, namesize = fields[1], fields[6], fields[11]
        name_bytes = read_exact(proc.stdout, namesize)
        pad = (4 - ((110 + namesize) % 4)) % 4
        if pad:
          skip_exact(proc.stdout, pad)
        name = name_bytes[:-1].decode('utf-8', 'surrogateescape')
        if name.startswith('./'):
          name = name[2:]
        if name == 'TRAILER!!!':
          break
        mode_type = mode & 0o170000
        mapped = map_path(name)
        if mode_type == 0o040000:
          read_size = 0
          if mapped is not None:
            os.makedirs(os.path.join(out, mapped[0]), exist_ok=True)
        elif mapped is not None and mode_type == 0o120000:
          link = read_exact(proc.stdout, filesize).decode('utf-8', 'surrogateescape')
          target = os.path.join(out, mapped[0])
          os.makedirs(os.path.dirname(target), exist_ok=True)
          if os.path.lexists(target):
            os.unlink(target)
          os.symlink(link, target)
        elif mapped is not None and mode_type == 0o100000:
          if mapped[1]:
            content = transform_pkgconfig(
              read_exact(proc.stdout, filesize).decode('utf-8')
            ).encode('utf-8')
            write_target(os.path.join(out, mapped[0]), mode, content)
          else:
            target = os.path.join(out, mapped[0])
            os.makedirs(os.path.dirname(target), exist_ok=True)
            if os.path.lexists(target):
              os.unlink(target)
            with open(target, 'wb') as destination:
              remaining = filesize
              while remaining > 0:
                chunk = proc.stdout.read(min(remaining, 1 << 20))
                if not chunk:
                  raise SystemExit('mkl: truncated RPM payload')
                destination.write(chunk)
                remaining -= len(chunk)
            os.chmod(target, mode & 0o777)
        else:
          skip_exact(proc.stdout, filesize)
        pad = (4 - (filesize % 4)) % 4
        if pad:
          skip_exact(proc.stdout, pad)
    finally:
      proc.stdout.close()
      if proc.wait() != 0:
        raise SystemExit(f'mkl: failed to decompress {path}')
  finally:
    os.unlink(temp_name)


for rpm_path in rpm_paths:
  extract_rpm(rpm_path)

lib = os.path.join(out, 'lib')
rt = os.path.join(lib, 'libmkl_rt.so')
if not os.path.lexists(rt):
  raise SystemExit('mkl: missing libmkl_rt.so')
for name in (
  'libblas.so',
  'libcblas.so',
  'liblapack.so',
  'liblapacke.so',
  'libblas.so.3',
  'libcblas.so.3',
  'liblapack.so.3',
  'liblapacke.so.3',
):
  link = os.path.join(lib, name)
  if os.path.lexists(link):
    os.unlink(link)
  os.symlink(rt, link)
PY
'''
  )
)

_MKL_URL = 'https://yum.repos.intel.com/oneapi/'

nix_mkl = package(
  name='mkl',
  version='2023.1.0.46342',
  source=origin(
    name='intel-oneapi-mkl-2023.1.0-2023.1.0-46342.x86_64.rpm',
    sha256='10za9zwb0sp40zingypq1wmpdybvngbrawd3k4k51mvyfhvcyqiw',
    url=(
      _MKL_URL
      + 'intel-oneapi-mkl-2023.1.0-2023.1.0-46342.x86_64.rpm'
    ),
  ),
  sources=(
    origin(
      name='intel-oneapi-mkl-common-2023.1.0-2023.1.0-46342.noarch.rpm',
      sha256='074lrx9kmhcll8572jjr75gnd53jd2hyr7ripaxd28bzch9m6fy3',
      url=(
        _MKL_URL
        + 'intel-oneapi-mkl-common-2023.1.0-2023.1.0-46342.noarch.rpm'
      ),
    ),
    origin(
      name='intel-oneapi-mkl-common-devel-2023.1.0-2023.1.0-46342.noarch.rpm',
      sha256='1clx39hg4k0l0j2qxljzxkc8vks4qm6giadv1kh8qcw5kjdbqrii',
      url=(
        _MKL_URL
        + 'intel-oneapi-mkl-common-devel-2023.1.0-2023.1.0-46342.noarch.rpm'
      ),
    ),
    origin(
      name='intel-oneapi-mkl-devel-2023.1.0-2023.1.0-46342.x86_64.rpm',
      sha256='1srlrzvh73lqsfbi4kbcl4fh4d4k55fpvsjmvysds8rdg68vkfh2',
      url=(
        _MKL_URL
        + 'intel-oneapi-mkl-devel-2023.1.0-2023.1.0-46342.x86_64.rpm'
      ),
    ),
    origin(
      name='intel-oneapi-openmp-2023.1.0-2023.1.0-46305.x86_64.rpm',
      sha256='10xh0qmz6236yj856vkdx83q6b7v8iq3yagyg2mzq4h0zvf4683k',
      url=_MKL_URL + 'intel-oneapi-openmp-2023.1.0-2023.1.0-46305.x86_64.rpm',
    ),
    origin(
      name='intel-oneapi-tbb-2021.9.0-2021.9.0-43484.x86_64.rpm',
      sha256='00y8g6d1g0dkbxhg5wmlpf3q8jr36slkspi81l59fmlqv10njcm7',
      url=_MKL_URL + 'intel-oneapi-tbb-2021.9.0-2021.9.0-43484.x86_64.rpm',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_EXTRACT,))),
  native_inputs=(xz,),
  impure_host_toolchain=True,
  synopsis='Intel OneAPI Math Kernel Library',
  home_page='https://software.intel.com/en-us/mkl',
  license='ISSL',
)
