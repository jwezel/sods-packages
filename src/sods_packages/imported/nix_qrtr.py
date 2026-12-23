# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import meson_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package

_QRTR_FLAGS = (
  Text('-Dsystemd-service=disabled'),
  Text('-Dqrtr-ns=disabled'),
)

nix_qrtr = package(
  name='qrtr',
  version='1.2',
  source=origin(
    name='qrtr-1.2.tar.gz',
    sha256='0llankycbrpf0brsmm7w6y1jx0h8c93c0riwn63i5rvg4j0bz0ks',
    url='https://github.com/linux-msm/qrtr/archive/refs/tags/v1.2.tar.gz',
  ),
  build_system=meson_build_system,
  configure_flags=_QRTR_FLAGS,
  impure_host_toolchain=True,
  synopsis='Userspace reference implementation of the Qualcomm IPC Router',
  home_page='https://github.com/linux-msm/qrtr',
  license='BSD-3-Clause',
)
