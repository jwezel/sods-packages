# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_libxml2 import nix_libxml2
from sods_packages.imported.nix_perl import nix_perl

# Nixpkgs' foomatic-db-ppds has no ``src``: it runs foomatic-compiledb from
# foomatic-db-engine against the XML database in foomatic-db and gzips the
# generated PPD files.  Package the same generation step manually.  The Perl
# modules used by the engine are built from their real CPAN releases; the
# engine and database sources are the same GitHub revisions as Nixpkgs.
_INSTALL = Shell(
  Text(
    r'''set -eu
libxml2=
while IFS='=' read -r name path; do
  case "$name" in
    libxml2|libxml2-2.15.4) libxml2=$path ;;
  esac
done <<EOF
${SODS_INPUTS:-}
EOF

engine_src=
clone_src=
dbi_src=
xml_libxml_src=
xml_sax_src=
xml_sax_base_src=
xml_ns_src=
while IFS='=' read -r name path; do
  case "$name" in
    foomatic-db-engine) engine_src=$path ;;
    Clone-0.46.tar.gz) clone_src=$path ;;
    DBI-1.656.tgz) dbi_src=$path ;;
    XML-LibXML-2.0213.tar.gz) xml_libxml_src=$path ;;
    XML-SAX-1.02.tar.gz) xml_sax_src=$path ;;
    XML-SAX-Base-1.09.tar.gz) xml_sax_base_src=$path ;;
    XML-NamespaceSupport-1.12.tar.gz) xml_ns_src=$path ;;
  esac
done <<EOF
${SODS_SOURCES:-}
EOF

for value in "$libxml2" "$engine_src" "$clone_src" "$dbi_src" \
  "$xml_libxml_src" "$xml_sax_src" "$xml_sax_base_src" "$xml_ns_src"; do
  if [ -z "$value" ]; then
    echo 'foomatic-db-ppds: missing source or input' >&2
    exit 1
  fi
done

work="$TMPDIR/work"
rm -rf "$work"
mkdir -p "$work"

perl_prefix="$work/perl5"
perl_arch=$(perl -MConfig -e 'print $Config{archname}')
export PERL5LIB="$perl_prefix/lib/perl5:$perl_prefix/lib/perl5/$perl_arch"

build_module() {
  archive=$1
  dir=$2
  mkdir -p "$work/$dir"
  tar xf "$archive" -C "$work/$dir" --strip-components=1
  (
    cd "$work/$dir"
    if [ "$dir" = XML-LibXML-2.0213 ]; then
      sed -i 's|^use Alien::Base::Wrapper.*||' Makefile.PL
      sed -i \
        "s|^my %xsbuild = Alien::Base::Wrapper->mm_args;.*|my %xsbuild = (INC => '-I$libxml2/include -I$libxml2/include/libxml2', LIBS => ['-L$libxml2/lib -lxml2', '-Wl,-rpath,$libxml2/lib']);|" \
        Makefile.PL
    fi
    perl Makefile.PL INSTALL_BASE="$perl_prefix"
    make -j"${SODS_JOBS:-1}"
    SKIP_SAX_INSTALL=1 make install
  )
}

build_module "$xml_ns_src" XML-NamespaceSupport-1.12
build_module "$xml_sax_base_src" XML-SAX-Base-1.09
build_module "$xml_sax_src" XML-SAX-1.02
build_module "$clone_src" Clone-0.46
build_module "$dbi_src" DBI-1.656
build_module "$xml_libxml_src" XML-LibXML-2.0213

mkdir -p "$work/engine"
cp -a "$engine_src/." "$work/engine/"
chmod -R u+w "$work/engine"
(
  cd "$work/engine"
  ./make_configure
  PERL="$(command -v perl)" ./configure \
    --prefix="$work/engine/out" \
    --sysconfdir="$work/engine/out/etc" \
    LIBDIR="$work/engine/out/share/foomatic" \
    PERLPREFIX="$work/engine/out"
  make defaults
)

export FOOMATICDB="$src"
export PERL5LIB="$work/engine/lib:$PERL5LIB"
mkdir -p "$out/share/cups/model"
perl -I"$work/engine/lib" "$work/engine/foomatic-compiledb" \
  -j "${SODS_JOBS:-1}" \
  -d "$out/share/cups/model/foomatic-db-ppds"
find -H "$out/share/cups/model/foomatic-db-ppds" -type f -iname '*.ppd' \
  -print0 |
  xargs -0r -n 64 -P "${SODS_JOBS:-1}" gzip -9n'''
  )
)

nix_foomatic_db_ppds = package(
  name='foomatic-db-ppds',
  version='0-unstable-2026-12-08',
  source=origin(
    name='foomatic-db',
    sha256='0h585q5m9l0i1g4kcnklnsd852hvimzayc8gx2ns6swzyqyglp04',
    url='https://github.com/OpenPrinting/foomatic-db/archive/3029033f170819f788e06c4eb063fa67930f776b.tar.gz',
    recursive=True,
    directory=True,
  ),
  sources=(
    origin(
      name='foomatic-db-engine',
      sha256='0xvrl8wr6ksyqk0dqfkvvh9jgzprbh9n0sq5w16sgnc7pld8b4f2',
      url='https://github.com/OpenPrinting/foomatic-db-engine/archive/e4e7b9cd28ba160428f82bc5234559d1f50e5c42.tar.gz',
      recursive=True,
      directory=True,
    ),
    origin(
      name='Clone-0.46.tar.gz',
      sha256='0yv9j1cdbbqa9bf84hsvksmicgjirdk01pf0d3gvpmlb9igfvpma',
      url='https://cpan.metacpan.org/authors/id/G/GA/GARU/Clone-0.46.tar.gz',
      urls=(
        'https://cpan.perl.org/authors/id/G/GA/GARU/Clone-0.46.tar.gz',
        'https://mirrors.kernel.org/CPAN/authors/id/G/GA/GARU/Clone-0.46.tar.gz',
        'https://backpan.perl.org/authors/id/G/GA/GARU/Clone-0.46.tar.gz',
      ),
    ),
    origin(
      name='DBI-1.656.tgz',
      sha256='1w3f1991a411bxgdsy1l35l3xc00389xc8w7b7a1x580xyd2npxb',
      url='https://cpan.metacpan.org/authors/id/H/HM/HMBRAND/DBI-1.656.tgz',
      urls=(
        'https://cpan.perl.org/authors/id/H/HM/HMBRAND/DBI-1.656.tgz',
        'https://mirrors.kernel.org/CPAN/authors/id/H/HM/HMBRAND/DBI-1.656.tgz',
        'https://backpan.perl.org/authors/id/H/HM/HMBRAND/DBI-1.656.tgz',
      ),
    ),
    origin(
      name='XML-LibXML-2.0213.tar.gz',
      sha256='1aq2k14baa3g7giv778qyx4fchaqbax1bgzsllkfld5cc5firwia',
      url='https://cpan.metacpan.org/authors/id/T/TO/TODDR/XML-LibXML-2.0213.tar.gz',
      urls=(
        'https://cpan.perl.org/authors/id/T/TO/TODDR/XML-LibXML-2.0213.tar.gz',
        'https://mirrors.kernel.org/CPAN/authors/id/T/TO/TODDR/XML-LibXML-2.0213.tar.gz',
        'https://backpan.perl.org/authors/id/T/TO/TODDR/XML-LibXML-2.0213.tar.gz',
      ),
    ),
    origin(
      name='XML-SAX-1.02.tar.gz',
      sha256='0am13vnv8qsjafr5ljakwnkhlwpk15sga02z8mxsg9is0j3w61j5',
      url='https://cpan.metacpan.org/authors/id/G/GR/GRANTM/XML-SAX-1.02.tar.gz',
      urls=(
        'https://cpan.perl.org/authors/id/G/GR/GRANTM/XML-SAX-1.02.tar.gz',
        'https://mirrors.kernel.org/CPAN/authors/id/G/GR/GRANTM/XML-SAX-1.02.tar.gz',
        'https://backpan.perl.org/authors/id/G/GR/GRANTM/XML-SAX-1.02.tar.gz',
      ),
    ),
    origin(
      name='XML-SAX-Base-1.09.tar.gz',
      sha256='1l1ai9g1z11ja7mvnfl5mj346r13jyckbg9qlw6c2izglidkbjv6',
      url='https://cpan.metacpan.org/authors/id/G/GR/GRANTM/XML-SAX-Base-1.09.tar.gz',
      urls=(
        'https://cpan.perl.org/authors/id/G/GR/GRANTM/XML-SAX-Base-1.09.tar.gz',
        'https://mirrors.kernel.org/CPAN/authors/id/G/GR/GRANTM/XML-SAX-Base-1.09.tar.gz',
        'https://backpan.perl.org/authors/id/G/GR/GRANTM/XML-SAX-Base-1.09.tar.gz',
      ),
    ),
    origin(
      name='XML-NamespaceSupport-1.12.tar.gz',
      sha256='1vz5pbi4lm5fhq2slrs2hlp6bnk29863abgjlcx43l4dky2rbsa7',
      url='https://cpan.metacpan.org/authors/id/P/PE/PERIGRIN/XML-NamespaceSupport-1.12.tar.gz',
      urls=(
        'https://cpan.perl.org/authors/id/P/PE/PERIGRIN/XML-NamespaceSupport-1.12.tar.gz',
        'https://mirrors.kernel.org/CPAN/authors/id/P/PE/PERIGRIN/XML-NamespaceSupport-1.12.tar.gz',
        'https://backpan.perl.org/authors/id/P/PE/PERIGRIN/XML-NamespaceSupport-1.12.tar.gz',
      ),
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(
    nix_perl,
    nix_libxml2,
  ),
  impure_host_toolchain=True,
  license_free=True,
  synopsis='OpenPrinting ppd files',
  home_page='https://openprinting.github.io/projects/02-foomatic/',
  license='LicenseRef-nixos-free',
  needs_source_dir=False,
)
