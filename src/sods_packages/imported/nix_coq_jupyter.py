# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_coq_jupyter_deps import nix_coq_jupyter_deps

# Nixpkgs builds coq-kernel as a makeWrapper launcher around python -m
# coq_jupyter from the coq_jupyter source plus Coq.  The coq-jupyter-deps
# package bundles the Ubuntu Python 3.12, Coq and Jupyter runtime debs, so
# this package installs the pure Python kernel and wraps the bundled
# interpreter with the matching COQLIB, OCAMLFIND_CONF and PYTHONPATH.
_INSTALL = Shell(
  Text(
    r'''set -eu
deps=
while IFS='=' read -r name path; do
  if [ "$name" = "coq-jupyter-deps" ]; then deps=$path; fi
done <<EOF
${SODS_INPUTS:-}
EOF
if [ -z "$deps" ]; then
  echo 'coq-jupyter: missing coq-jupyter-deps input' >&2
  exit 1
fi
work="$TMPDIR/coq_jupyter"
mkdir -p "$work" "$out/lib/python3/dist-packages" "$out/bin"
tar xzf "$src" --strip-components=1 -C "$work"
cp -a "$work/coq_jupyter" "$out/lib/python3/dist-packages/"
{
  printf '%s\n' '#!/bin/sh'
  printf 'export PYTHONHOME="%s"\n' "$deps"
  printf 'export PYTHONPATH="%s/lib/python3/dist-packages:%s/lib/python3/dist-packages${PYTHONPATH:+:$PYTHONPATH}"\n' "$out" "$deps"
  printf 'export LD_LIBRARY_PATH="%s/lib/x86_64-linux-gnu:%s/lib/ocaml/stublibs:%s/lib/ocaml${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"\n' "$deps" "$deps" "$deps"
  printf 'export COQLIB="%s/lib/ocaml/coq"\n' "$deps"
  printf 'export OCAMLFIND_CONF="%s/etc/ocamlfind.conf"\n' "$deps"
  printf 'export PATH="%s/bin:$PATH"\n' "$deps"
  printf 'exec "%s/bin/python3.12" -m coq_jupyter "$@"\n' "$deps"
} > "$out/bin/coq-kernel"
chmod 755 "$out/bin/coq-kernel"'''
  )
)

nix_coq_jupyter = package(
  name='coq-jupyter',
  version='1.6.0',
  source=origin(
    name='source',
    sha256='1y7na8zm14an24y4nk6s39ad6vjmdp1kbx71k5knn6w6nad3mrrr',
    url='https://github.com/EugeneLoy/coq_jupyter/archive/v1.6.0.tar.gz',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_coq_jupyter_deps,),
  impure_host_toolchain=True,
  synopsis='Jupyter kernel for Coq',
  home_page='https://github.com/EugeneLoy/coq_jupyter',
  license='Apache-2.0',
)
