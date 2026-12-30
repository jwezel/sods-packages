# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.pkgs.buildsystems import pyproject_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_backports_entry_points_selectable import (
  nix_backports_entry_points_selectable,
)
from sods_packages.imported.nix_certifi import nix_certifi
from sods_packages.imported.nix_charset_normalizer import nix_charset_normalizer
from sods_packages.imported.nix_click_8_5_1 import nix_click_8_5_1
from sods_packages.imported.nix_deprecated import nix_deprecated
from sods_packages.imported.nix_editables import nix_editables
from sods_packages.imported.nix_hatch_requirements_txt import (
  nix_hatch_requirements_txt,
)
from sods_packages.imported.nix_hatch_vcs import nix_hatch_vcs
from sods_packages.imported.nix_hatchling import nix_hatchling
from sods_packages.imported.nix_idna import nix_idna
from sods_packages.imported.nix_installer import nix_installer
from sods_packages.imported.nix_nss_cacert import nix_nss_cacert
from sods_packages.imported.nix_packaging import nix_packaging
from sods_packages.imported.nix_pathspec import nix_pathspec
from sods_packages.imported.nix_pluggy import nix_pluggy
from sods_packages.imported.nix_python3 import nix_python3
from sods_packages.imported.nix_python_magic import nix_python_magic
from sods_packages.imported.nix_pyyaml import nix_pyyaml
from sods_packages.imported.nix_requests import nix_requests
from sods_packages.imported.nix_sentry_sdk import nix_sentry_sdk
from sods_packages.imported.nix_setuptools import nix_setuptools
from sods_packages.imported.nix_setuptools_scm import nix_setuptools_scm
from sods_packages.imported.nix_tenacity import nix_tenacity
from sods_packages.imported.nix_trove_classifiers import nix_trove_classifiers
from sods_packages.imported.nix_urllib3 import nix_urllib3
from sods_packages.imported.nix_vcs_versioning import nix_vcs_versioning
from sods_packages.imported.nix_wheel import nix_wheel
from sods_packages.imported.nix_wrapt import nix_wrapt

# Nixpkgs' ``swh`` is a writeShellApplication wrapper around a
# python.withPackages environment that only provides the ``swh`` console
# script from swh-core, so the wrapper itself has no source.  Build that
# console script directly from the real swh-core release instead.
nix_swh = package(
  name='swh',
  version='5.1.2',
  source=origin(
    name='source',
    sha256='1i938ii9jr17mcamnnlwv2m7s1jgh6n6gjqzj2wsccwz9l8pg6hs',
    url=(
      'https://gitlab.softwareheritage.org/api/v4/projects/swh%2Fdevel%2F'
      'swh-core/repository/archive.tar.gz?sha=refs%2Ftags%2Fv5.1.2'
    ),
    recursive=True,
    directory=True,
  ),
  build_system=pyproject_build_system,
  outputs=('out',),
  inputs=(
    nix_backports_entry_points_selectable,
    nix_certifi,
    nix_charset_normalizer,
    nix_click_8_5_1,
    nix_deprecated,
    nix_editables,
    nix_hatch_requirements_txt,
    nix_hatch_vcs,
    nix_hatchling,
    nix_idna,
    nix_installer,
    nix_nss_cacert,
    nix_packaging,
    nix_pathspec,
    nix_pluggy,
    nix_python3,
    nix_python_magic,
    nix_pyyaml,
    nix_requests,
    nix_sentry_sdk,
    nix_setuptools,
    nix_setuptools_scm,
    nix_tenacity,
    nix_trove_classifiers,
    nix_urllib3,
    nix_vcs_versioning,
    nix_wheel,
    nix_wrapt,
  ),
  impure_host_toolchain=True,
  synopsis='Software Heritage command-line client',
  home_page='https://gitlab.softwareheritage.org/swh/devel/swh-core',
  license='GPL-3.0-only',
)
