# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_CPANPLUS import nix_CPANPLUS
from sods_packages.imported.nix_Getopt_Long_Descriptive import nix_Getopt_Long_Descriptive
from sods_packages.imported.nix_Log_Log4perl import nix_Log_Log4perl
from sods_packages.imported.nix_Readonly import nix_Readonly
from sods_packages.imported.nix_perl import nix_perl

# Nixpkgs builds nix-generate-from-cpan from the Nixpkgs-local
# maintainers/scripts/nix-generate-from-cpan.pl helper, copies it to
# $out/bin and wraps it to set PERL5LIB to the Perl module inputs.  It has no
# separate upstream release; fetch the script from the pinned Nixpkgs revision
# and generate a wrapper that puts the direct and transitive Perl module
# library trees on PERL5LIB.
_NIXPKGS_REV = '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6'
_NIXPKGS_RAW = (
  'https://raw.githubusercontent.com/NixOS/nixpkgs/'
  f'{_NIXPKGS_REV}/maintainers/scripts/nix-generate-from-cpan.pl'
)

_INSTALL = Shell(
  Text(
    r'''set -eu
perl=
roots=
for entry in ${SODS_INPUTS:-}; do
  prefix=${entry#*=}
  if [ -z "$perl" ] && [ -x "$prefix/bin/perl" ]; then
    perl="$prefix/bin/perl"
  fi
  if [ -d "$prefix/lib/perl5" ]; then
    roots="$roots $prefix/lib/perl5"
  fi
done
if [ -z "$perl" ]; then
  echo 'nix-generate-from-cpan: missing perl input' >&2
  exit 1
fi
mkdir -p "$out/bin" "$out/libexec"
sed "1s|.*|#!$perl|" "$src" > "$out/libexec/nix-generate-from-cpan.pl"
chmod 755 "$out/libexec/nix-generate-from-cpan.pl"
cat > "$out/bin/nix-generate-from-cpan" <<EOF
#!/bin/sh
perl='$perl'
script='$out/libexec/nix-generate-from-cpan.pl'
seen=:
add_root() {
  case ":\$PERL5LIB:" in
    *":\$1:"*) ;;
    *) PERL5LIB=\${PERL5LIB:+\$PERL5LIB:}\$1 ;;
  esac
}
scan() {
  base=\$1
  case "\$seen" in
    *":\$base:"*) return ;;
  esac
  seen="\$seen\$base:"
  if [ ! -d "\$base" ]; then return; fi
  add_root "\$base"
  for directory in \$(find "\$base" -mindepth 1 -maxdepth 3 -type d \\( -name site_perl -o -name vendor_perl -o -name '[0-9]*' -o -name '*-*' \\) 2>/dev/null | sort); do
    add_root "\$directory"
  done
  if [ -f "\$base/.sods-perl5lib" ]; then
    while IFS= read -r child; do
      [ -n "\$child" ] && scan "\$child"
    done < "\$base/.sods-perl5lib"
  fi
}
for root in $roots; do
  scan "\$root"
done
export PERL5LIB
exec "\$perl" "\$script" "\$@"
EOF
chmod 755 "$out/bin/nix-generate-from-cpan"'''
  )
)

nix_generate_from_cpan = package(
  name='nix-generate-from-cpan',
  version='3',
  source=origin(
    name='nix-generate-from-cpan.pl',
    sha256='sha256-26zMsCacu0GDa+K83TWCCEMJkKZ1Wb6Bnt5OEDqvKdQ=',
    url=_NIXPKGS_RAW,
    executable=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  inputs=(
    nix_perl,
    nix_Getopt_Long_Descriptive,
    nix_CPANPLUS,
    nix_Readonly,
    nix_Log_Log4perl,
  ),
  impure_host_toolchain=True,
  synopsis='Utility to generate a Nix expression for a Perl package from CPAN',
  home_page='https://github.com/NixOS/nixpkgs',
  license='MIT',
)
