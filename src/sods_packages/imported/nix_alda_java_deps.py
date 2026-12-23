# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/share/java"
while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  cp "$path" "$out/share/java/$name"
done <<SOURCES
$SODS_SOURCES
SOURCES'''
  )
)

nix_alda_java_deps = package(
  name='alda-java-deps',
  version='2.3.2',
  sources=(
    origin(
      name='clikt-2.4.0.jar',
      sha256='cb6d42d3b7e5194a2beceeb4cb62f261bb5e17464efd41285823b1d02697e4d3',
      url='https://repo1.maven.org/maven2/com/github/ajalt/clikt/2.4.0/clikt-2.4.0.jar',
    ),
    origin(
      name='directories-11.jar',
      sha256='efb3ce30b32fffda8de6666da48602207392f7e3966e0c2e5caf762d5f31b4d0',
      url='https://repo1.maven.org/maven2/io/github/soc/directories/11/directories-11.jar',
    ),
    origin(
      name='javaosc-core-0.8.jar',
      sha256='ecf3ff99ef2123870e516b42e1ecbe2438931ea80f3a9005581de3e09c4f11ad',
      url='https://repo1.maven.org/maven2/com/illposed/osc/javaosc-core/0.8/javaosc-core-0.8.jar',
    ),
    origin(
      name='klaxon-5.5.jar',
      sha256='7f70ecba1cdce3d0cea5c94eaae19e6d0c5a82181b6c24d3dd808a3419e83663',
      url='https://repo1.maven.org/maven2/com/beust/klaxon/5.5/klaxon-5.5.jar',
    ),
    origin(
      name='kotlin-logging-1.7.7.jar',
      sha256='d7058088ef6a4ba62e09da796772f802ed1b4ca8849e071f51a13c06727bc8d5',
      url='https://repo1.maven.org/maven2/io/github/microutils/kotlin-logging/1.7.7/kotlin-logging-1.7.7.jar',
    ),
    origin(
      name='log4j-api-2.17.0.jar',
      sha256='ab9cadc80e234580e3f3c8c18644314fccd4b3cd3f7085d4e934866cb561b95d',
      url='https://repo1.maven.org/maven2/org/apache/logging/log4j/log4j-api/2.17.0/log4j-api-2.17.0.jar',
    ),
    origin(
      name='log4j-core-2.17.0.jar',
      sha256='65c33dc9b24a5e5f6cacae62680641582894749c7bf16c951032ef92f3e12a60',
      url='https://repo1.maven.org/maven2/org/apache/logging/log4j/log4j-core/2.17.0/log4j-core-2.17.0.jar',
    ),
    origin(
      name='log4j-slf4j-impl-2.17.0.jar',
      sha256='fadead3e99c6786d8fb4c2ccf78104c7ec629d47cdb0a0f14f48263961f17e2c',
      url='https://repo1.maven.org/maven2/org/apache/logging/log4j/log4j-slf4j-impl/2.17.0/log4j-slf4j-impl-2.17.0.jar',
    ),
    origin(
      name='slf4j-api-1.7.30.jar',
      sha256='cdba07964d1bb40a0761485c6b1e8c2f8fd9eb1d19c53928ac0d7f9510105c57',
      url='https://repo1.maven.org/maven2/org/slf4j/slf4j-api/1.7.30/slf4j-api-1.7.30.jar',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Java runtime dependencies for Alda',
  home_page='https://alda.io',
  license='EPL-2.0',
)
