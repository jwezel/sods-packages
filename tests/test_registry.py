from __future__ import annotations

from sods.core.values import Map
from sods_packages import PACKAGES


def test_registry_is_a_valid_package_map() -> None:
  assert isinstance(PACKAGES, Map)
  for name in PACKAGES:
    assert PACKAGES[name].name == name
