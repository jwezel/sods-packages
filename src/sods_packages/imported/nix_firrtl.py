# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_openjdk_bin_alda import nix_openjdk_bin_alda

_INSTALL = Shell(
  Text(
    r'''set -eu
input_path() {
  printf '%s\n' "$SODS_INPUTS" | sed -n "s/^$1=//p" | head -n 1
}
JDK=$(input_path openjdk-bin-alda)
mkdir -p "$out/bin" "$out/share/java"
printf '%s\n' "$SODS_SOURCES" | while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  cp "$path" "$out/share/java/$name"
done
cat > "$out/bin/firrtl" <<EOF
#!/bin/sh
exec "$JDK/bin/java" -cp "$out/share/java/*" firrtl.stage.FirrtlMain "\$@"
EOF
chmod 755 "$out/bin/firrtl"'''
  )
)

nix_firrtl = package(
  name='firrtl',
  version='1.5.6',
  sources=(
    origin(
      name='nscala-time_2.13-2.22.0.jar',
      sha256='7fcdf69482982f0dd3f48b7dac27f091e3f1e3cb80eae4c7ac73890d51095c9c',
      url='https://repo1.maven.org/maven2/com/github/nscala-time/nscala-time_2.13/2.22.0/nscala-time_2.13-2.22.0.jar',
    ),
    origin(
      name='scopt_2.13-3.7.1.jar',
      sha256='6592cd15368f6e26d1d73f81ed5bc93cf0dea713b8b2936a8f2f0edd3b392820',
      url='https://repo1.maven.org/maven2/com/github/scopt/scopt_2.13/3.7.1/scopt_2.13-3.7.1.jar',
    ),
    origin(
      name='protobuf-java-3.18.2.jar',
      sha256='5314602fe3ebc8b2deafa11a7d2a67e755c7aafa10ff3a7c5300d960d3b1aedd',
      url='https://repo1.maven.org/maven2/com/google/protobuf/protobuf-java/3.18.2/protobuf-java-3.18.2.jar',
    ),
    origin(
      name='geny_2.13-0.7.0.jar',
      sha256='8bcd76c0142ed008033705834a6f98a7ccb49ac0568ec07a1e3b6a955cc025a8',
      url='https://repo1.maven.org/maven2/com/lihaoyi/geny_2.13/0.7.0/geny_2.13-0.7.0.jar',
    ),
    origin(
      name='os-lib_2.13-0.8.0.jar',
      sha256='a1522891ba5a39b26ee5af28f22821718c784ae1e131fc3f976adea4ba097533',
      url='https://repo1.maven.org/maven2/com/lihaoyi/os-lib_2.13/0.8.0/os-lib_2.13-0.8.0.jar',
    ),
    origin(
      name='paranamer-2.8.jar',
      sha256='688cb118a6021d819138e855208c956031688be4b47a24bb615becc63acedf07',
      url='https://repo1.maven.org/maven2/com/thoughtworks/paranamer/paranamer/2.8/paranamer-2.8.jar',
    ),
    origin(
      name='firrtl_2.13-1.5.6.jar',
      sha256='78cebf596d56ed4971bdd29adf12505dca8504a7bdfb8b2fea55f58599e62a44',
      url='https://repo1.maven.org/maven2/edu/berkeley/cs/firrtl_2.13/1.5.6/firrtl_2.13-1.5.6.jar',
    ),
    origin(
      name='data-class_2.13-0.2.5.jar',
      sha256='debdf4eca3430173c5af8300276e194437b2c6c6608aca3a285fd3d98be54ce7',
      url='https://repo1.maven.org/maven2/io/github/alexarchambault/data-class_2.13/0.2.5/data-class_2.13-0.2.5.jar',
    ),
    origin(
      name='joda-time-2.10.1.jar',
      sha256='d269671656767e05a58dd634cbafc36ed70d417220b058d11c0d88dfd281616d',
      url='https://repo1.maven.org/maven2/joda-time/joda-time/2.10.1/joda-time-2.10.1.jar',
    ),
    origin(
      name='moultingyaml_2.13-0.4.2.jar',
      sha256='a304da2389f760f1a36513d8b10ba546d50243cf0b94415ea2a76906114d7197',
      url='https://repo1.maven.org/maven2/net/jcazevedo/moultingyaml_2.13/0.4.2/moultingyaml_2.13-0.4.2.jar',
    ),
    origin(
      name='antlr4-runtime-4.9.3.jar',
      sha256='131a6594969bc4f321d652ea2a33bc0e378ca312685ef87791b2c60b29d01ea5',
      url='https://repo1.maven.org/maven2/org/antlr/antlr4-runtime/4.9.3/antlr4-runtime-4.9.3.jar',
    ),
    origin(
      name='commons-lang3-3.11.jar',
      sha256='4ee380259c068d1dbe9e84ab52186f2acd65de067ec09beff731fca1697fdb16',
      url='https://repo1.maven.org/maven2/org/apache/commons/commons-lang3/3.11/commons-lang3-3.11.jar',
    ),
    origin(
      name='commons-text-1.9.jar',
      sha256='0812f284ac5dd0d617461d9a2ab6ac6811137f25122dfffd4788a4871e732d00',
      url='https://repo1.maven.org/maven2/org/apache/commons/commons-text/1.9/commons-text-1.9.jar',
    ),
    origin(
      name='joda-convert-2.2.0.jar',
      sha256='6d9c8050943dce3e6e6cfb028a7cbd5fd46555c7edf89bf0d829061ff5d2ade6',
      url='https://repo1.maven.org/maven2/org/joda/joda-convert/2.2.0/joda-convert-2.2.0.jar',
    ),
    origin(
      name='json4s-ast_2.13-3.6.12.jar',
      sha256='82f43c11d8ffcce40bf724c0775a1690228620a2a20f1a218535165326dece54',
      url='https://repo1.maven.org/maven2/org/json4s/json4s-ast_2.13/3.6.12/json4s-ast_2.13-3.6.12.jar',
    ),
    origin(
      name='json4s-core_2.13-3.6.12.jar',
      sha256='1fb226e4f297514f6e9f4a8f9894c6bf7e071a432b4f568e7ac0fc23469f8ee2',
      url='https://repo1.maven.org/maven2/org/json4s/json4s-core_2.13/3.6.12/json4s-core_2.13-3.6.12.jar',
    ),
    origin(
      name='json4s-native_2.13-3.6.12.jar',
      sha256='2cd3689610b78a41578085e7e9158af577183789bd7ff65baaeb0adc705f011f',
      url='https://repo1.maven.org/maven2/org/json4s/json4s-native_2.13/3.6.12/json4s-native_2.13-3.6.12.jar',
    ),
    origin(
      name='json4s-scalap_2.13-3.6.12.jar',
      sha256='5667cb95fb5b8c979b20a6821c694ffa34db5ac5768611763c81bd67a552bccf',
      url='https://repo1.maven.org/maven2/org/json4s/json4s-scalap_2.13/3.6.12/json4s-scalap_2.13-3.6.12.jar',
    ),
    origin(
      name='scala-library-2.13.7.jar',
      sha256='a8bc08f3b9ff93d0496032bf2677163071b8d212992f41dbf04212e07d91616b',
      url='https://repo1.maven.org/maven2/org/scala-lang/scala-library/2.13.7/scala-library-2.13.7.jar',
    ),
    origin(
      name='scala-reflect-2.13.7.jar',
      sha256='a7bc4eca6970083d426a8d081aec313c7b7207d5f83b6724995e34078edc5cbb',
      url='https://repo1.maven.org/maven2/org/scala-lang/scala-reflect/2.13.7/scala-reflect-2.13.7.jar',
    ),
    origin(
      name='scala-parallel-collections_2.13-1.0.4.jar',
      sha256='68f266c4fa37cb20a76e905ad940e241190ce288b7e4a9877f1dd1261cd1a9a7',
      url='https://repo1.maven.org/maven2/org/scala-lang/modules/scala-parallel-collections_2.13/1.0.4/scala-parallel-collections_2.13-1.0.4.jar',
    ),
    origin(
      name='snakeyaml-1.26.jar',
      sha256='d87d607e500885356c03c1cae61e8c2e05d697df8787d5aba13484c2eb76a844',
      url='https://repo1.maven.org/maven2/org/yaml/snakeyaml/1.26/snakeyaml-1.26.jar',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_openjdk_bin_alda,),
  impure_host_toolchain=True,
  synopsis='Flexible Intermediate Representation for RTL',
  home_page='https://www.chisel-lang.org/firrtl/',
  license='Apache-2.0',
)
