# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Every module in the build list needs its go.mod, and only modules that
# provide packages imported by the binary need their zip.  SODS feeds these
# into a file:// GOPROXY so ``go build`` runs offline.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$TMPDIR"
cat > "$TMPDIR/go-sources" <<'EOF'
go-mod-000.mod github.com/davecgh/go-spew/@v/v1.1.1.mod
go-mod-001.zip github.com/davecgh/go-spew/@v/v1.1.1.zip
go-mod-002.mod github.com/google/go-cmp/@v/v0.5.2.mod
go-mod-003.mod github.com/google/go-cmp/@v/v0.5.9.mod
go-mod-004.zip github.com/google/go-cmp/@v/v0.5.9.zip
go-mod-005.mod github.com/google/go-github/v45/@v/v45.2.0.mod
go-mod-006.zip github.com/google/go-github/v45/@v/v45.2.0.zip
go-mod-007.mod github.com/google/go-querystring/@v/v1.1.0.mod
go-mod-008.zip github.com/google/go-querystring/@v/v1.1.0.zip
go-mod-009.mod github.com/logrusorgru/aurora/@v/v2.0.3+incompatible.mod
go-mod-010.zip github.com/logrusorgru/aurora/@v/v2.0.3+incompatible.zip
go-mod-011.mod github.com/maxmind/mmdbwriter/@v/v1.0.0.mod
go-mod-012.zip github.com/maxmind/mmdbwriter/@v/v1.0.0.zip
go-mod-013.mod github.com/miekg/dns/@v/v1.1.57.mod
go-mod-014.zip github.com/miekg/dns/@v/v1.1.57.zip
go-mod-015.mod github.com/oschwald/geoip2-golang/@v/v1.9.0.mod
go-mod-016.zip github.com/oschwald/geoip2-golang/@v/v1.9.0.zip
go-mod-017.mod github.com/oschwald/maxminddb-golang/@v/v1.12.0.mod
go-mod-018.zip github.com/oschwald/maxminddb-golang/@v/v1.12.0.zip
go-mod-019.mod github.com/pmezard/go-difflib/@v/v1.0.0.mod
go-mod-020.zip github.com/pmezard/go-difflib/@v/v1.0.0.zip
go-mod-021.mod github.com/sagernet/sing/@v/v0.2.20-0.20231212123824-8836b6754226.mod
go-mod-022.zip github.com/sagernet/sing/@v/v0.2.20-0.20231212123824-8836b6754226.zip
go-mod-023.mod github.com/sagernet/sing-box/@v/v1.8.0-beta.3.mod
go-mod-024.zip github.com/sagernet/sing-box/@v/v1.8.0-beta.3.zip
go-mod-025.mod github.com/sagernet/sing-dns/@v/v0.1.11.mod
go-mod-026.zip github.com/sagernet/sing-dns/@v/v0.1.11.zip
go-mod-027.mod github.com/stretchr/testify/@v/v1.8.4.mod
go-mod-028.zip github.com/stretchr/testify/@v/v1.8.4.zip
go-mod-029.mod go4.org/netipx/@v/v0.0.0-20231129151722-fdeea329fbba.mod
go-mod-030.zip go4.org/netipx/@v/v0.0.0-20231129151722-fdeea329fbba.zip
go-mod-031.mod golang.org/x/crypto/@v/v0.16.0.mod
go-mod-032.zip golang.org/x/crypto/@v/v0.16.0.zip
go-mod-033.mod golang.org/x/mod/@v/v0.14.0.mod
go-mod-034.zip golang.org/x/mod/@v/v0.14.0.zip
go-mod-035.mod golang.org/x/net/@v/v0.19.0.mod
go-mod-036.zip golang.org/x/net/@v/v0.19.0.zip
go-mod-037.mod golang.org/x/sync/@v/v0.5.0.mod
go-mod-038.zip golang.org/x/sync/@v/v0.5.0.zip
go-mod-039.mod golang.org/x/sys/@v/v0.15.0.mod
go-mod-040.zip golang.org/x/sys/@v/v0.15.0.zip
go-mod-041.mod golang.org/x/tools/@v/v0.16.0.mod
go-mod-042.zip golang.org/x/tools/@v/v0.16.0.zip
go-mod-043.mod golang.org/x/xerrors/@v/v0.0.0-20191204190536-9bdfabe68543.mod
go-mod-044.mod gopkg.in/yaml.v3/@v/v3.0.1.mod
go-mod-045.zip gopkg.in/yaml.v3/@v/v3.0.1.zip
EOF
while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  dest=$(sed -n "s|^$name ||p" "$TMPDIR/go-sources")
  [ -n "$dest" ] || continue
  mkdir -p "$out/$(dirname "$dest")"
  cp "$path" "$out/$dest"
done <<SOURCES
$SODS_SOURCES
SOURCES'''
  )
)

nix_sing_geoip_go_modules = package(
  name='sing-geoip-go-modules',
  version='20240312',
  sources=(
    origin(
      name='go-mod-000.mod',
      sha256='bcb29393251237b79a17b6c19bf29134f43e8f438c3198988fcd461a1cdf05cc',
      url='https://proxy.golang.org/github.com/davecgh/go-spew/@v/v1.1.1.mod',
    ),
    origin(
      name='go-mod-001.zip',
      sha256='6b44a843951f371b7010c754ecc3cabefe815d5ced1c5b9409fb2d697e8a890d',
      url='https://proxy.golang.org/github.com/davecgh/go-spew/@v/v1.1.1.zip',
    ),
    origin(
      name='go-mod-002.mod',
      sha256='4036ab5636aa42bd313296cd3bfcb4c88912760c56a9e6655ae422d8767c80da',
      url='https://proxy.golang.org/github.com/google/go-cmp/@v/v0.5.2.mod',
    ),
    origin(
      name='go-mod-003.mod',
      sha256='e7c7669d4a1dd589ba3e024ba27f43f293db611fe075ce20d7b884370d63febd',
      url='https://proxy.golang.org/github.com/google/go-cmp/@v/v0.5.9.mod',
    ),
    origin(
      name='go-mod-004.zip',
      sha256='32450874ac756ef5d47f6b819305105304b9819045a16e3f105289b7cf252c51',
      url='https://proxy.golang.org/github.com/google/go-cmp/@v/v0.5.9.zip',
    ),
    origin(
      name='go-mod-005.mod',
      sha256='eeace6bc199f13212d08aaec8c554537522fa2b791a5f1d9724ee30991ddb503',
      url='https://proxy.golang.org/github.com/google/go-github/v45/@v/v45.2.0.mod',
    ),
    origin(
      name='go-mod-006.zip',
      sha256='aae09c73c288a9c3a76caae936875e176677da8d13fb9919b593ff30adbc42a6',
      url='https://proxy.golang.org/github.com/google/go-github/v45/@v/v45.2.0.zip',
    ),
    origin(
      name='go-mod-007.mod',
      sha256='788fceeedde0e64f169a38998343fad8afd360ec2e92fec0fe766641997e1ebf',
      url='https://proxy.golang.org/github.com/google/go-querystring/@v/v1.1.0.mod',
    ),
    origin(
      name='go-mod-008.zip',
      sha256='a6aafc01f5602e6177928751074e325792a654e1d92f0e238b8e8739656dd72b',
      url='https://proxy.golang.org/github.com/google/go-querystring/@v/v1.1.0.zip',
    ),
    origin(
      name='go-mod-009.mod',
      sha256='de69a149abcfb6500389425af4a48d80203ceccd1d8c2511e3e4bdcc4837f265',
      url='https://proxy.golang.org/github.com/logrusorgru/aurora/@v/v2.0.3+incompatible.mod',
    ),
    origin(
      name='go-mod-010.zip',
      sha256='d921c42a82279d0ee2b15068660e600897b4141826a9f9fb06998da3c0c9ab41',
      url='https://proxy.golang.org/github.com/logrusorgru/aurora/@v/v2.0.3+incompatible.zip',
    ),
    origin(
      name='go-mod-011.mod',
      sha256='59b0a899574f90501c94d57cdb71d52d271a8838cda0cd8c5e8fe3934c79507e',
      url='https://proxy.golang.org/github.com/maxmind/mmdbwriter/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-012.zip',
      sha256='c1dda8d021d701f8cea9597bc7d5eaf688e173f038e31261447b63f11fb7d67a',
      url='https://proxy.golang.org/github.com/maxmind/mmdbwriter/@v/v1.0.0.zip',
    ),
    origin(
      name='go-mod-013.mod',
      sha256='4f41763b13ca9a95486ac709b2fff536a706852fa484b3efcc6c843fb296fb27',
      url='https://proxy.golang.org/github.com/miekg/dns/@v/v1.1.57.mod',
    ),
    origin(
      name='go-mod-014.zip',
      sha256='50750ca3ebe181f8c16a3d5ccdbc4f7fe864ba6c731a8013d4df8678f901e1f6',
      url='https://proxy.golang.org/github.com/miekg/dns/@v/v1.1.57.zip',
    ),
    origin(
      name='go-mod-015.mod',
      sha256='4e5717b6cfe1d39771da93f063bdab503b7fa5db7f4bd31596d1814cda8c7838',
      url='https://proxy.golang.org/github.com/oschwald/geoip2-golang/@v/v1.9.0.mod',
    ),
    origin(
      name='go-mod-016.zip',
      sha256='2fc05b05b02aac3f86b4752d7517fa6063a0b0d2ea9f6c50d89432c98c907f62',
      url='https://proxy.golang.org/github.com/oschwald/geoip2-golang/@v/v1.9.0.zip',
    ),
    origin(
      name='go-mod-017.mod',
      sha256='45b76ac6efdd858450bdf00ab8c1d3adbfbed419d42d6ae15441646baeeac07e',
      url='https://proxy.golang.org/github.com/oschwald/maxminddb-golang/@v/v1.12.0.mod',
    ),
    origin(
      name='go-mod-018.zip',
      sha256='160a3e324bd889247553c362405f405800c955046499d5fa5d69c149218d9206',
      url='https://proxy.golang.org/github.com/oschwald/maxminddb-golang/@v/v1.12.0.zip',
    ),
    origin(
      name='go-mod-019.mod',
      sha256='74b2e766eb215377864d587badf57e95521f692d2a7860b3c7759093f9c9bec2',
      url='https://proxy.golang.org/github.com/pmezard/go-difflib/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-020.zip',
      sha256='de04cecc1a4b8d53e4357051026794bcbc54f2e6a260cfac508ce69d5d6457a0',
      url='https://proxy.golang.org/github.com/pmezard/go-difflib/@v/v1.0.0.zip',
    ),
    origin(
      name='go-mod-021.mod',
      sha256='191c563a7ce444955efe6290491959797aec70ded3e373e0034d45764eb4aee7',
      url='https://proxy.golang.org/github.com/sagernet/sing/@v/v0.2.20-0.20231212123824-8836b6754226.mod',
    ),
    origin(
      name='go-mod-022.zip',
      sha256='af25bd67fadc83570330fbc853bff59f8c3bf9e53e4c0089d5ace7216228e2a4',
      url='https://proxy.golang.org/github.com/sagernet/sing/@v/v0.2.20-0.20231212123824-8836b6754226.zip',
    ),
    origin(
      name='go-mod-023.mod',
      sha256='94f398440fecab8677ddb1072ac81700e8dcbcdde5794d87980348be642f4c21',
      url='https://proxy.golang.org/github.com/sagernet/sing-box/@v/v1.8.0-beta.3.mod',
    ),
    origin(
      name='go-mod-024.zip',
      sha256='4fbfa6ff0c1525e9e9ef326482042b9f0eb70cefd816186e2d9ea7fcb6e273b7',
      url='https://proxy.golang.org/github.com/sagernet/sing-box/@v/v1.8.0-beta.3.zip',
    ),
    origin(
      name='go-mod-025.mod',
      sha256='fe53170e93b4e190c91d90f6b9a25e58e07b8297c66ae0ac977fdb47b702d96b',
      url='https://proxy.golang.org/github.com/sagernet/sing-dns/@v/v0.1.11.mod',
    ),
    origin(
      name='go-mod-026.zip',
      sha256='e2aaaf9d5d3f435d74a049f37c3a12bcd799576ab908ca65571b49cdf388824a',
      url='https://proxy.golang.org/github.com/sagernet/sing-dns/@v/v0.1.11.zip',
    ),
    origin(
      name='go-mod-027.mod',
      sha256='05e26cd069285a33cf2af46fdacdef569d5ae185e7963a76c0178328f68e97f9',
      url='https://proxy.golang.org/github.com/stretchr/testify/@v/v1.8.4.mod',
    ),
    origin(
      name='go-mod-028.zip',
      sha256='e206daaede0bd03de060bdfbeb984ac2c49b83058753fffc93fe0c220ea87532',
      url='https://proxy.golang.org/github.com/stretchr/testify/@v/v1.8.4.zip',
    ),
    origin(
      name='go-mod-029.mod',
      sha256='567ffe55c30a5346e382d4e54ef8a82a80704c9a3979e30bb66309a9a244a70b',
      url='https://proxy.golang.org/go4.org/netipx/@v/v0.0.0-20231129151722-fdeea329fbba.mod',
    ),
    origin(
      name='go-mod-030.zip',
      sha256='e15f57de368c92b826010181906f26112ba3a0d7fde7d94c8a8c60c525dc4044',
      url='https://proxy.golang.org/go4.org/netipx/@v/v0.0.0-20231129151722-fdeea329fbba.zip',
    ),
    origin(
      name='go-mod-031.mod',
      sha256='dc40867bef3ca5179569cc2f8742bb618b8cc684b0d25a753250e81d6dc29442',
      url='https://proxy.golang.org/golang.org/x/crypto/@v/v0.16.0.mod',
    ),
    origin(
      name='go-mod-032.zip',
      sha256='02c2b4a7b873a701de441662387c8a6c2fc65eb26ed1a894155098b908ab906a',
      url='https://proxy.golang.org/golang.org/x/crypto/@v/v0.16.0.zip',
    ),
    origin(
      name='go-mod-033.mod',
      sha256='5c4ac0310a25330757039ccf3a98e75fefdbcb7d444ddd049230003a44945bde',
      url='https://proxy.golang.org/golang.org/x/mod/@v/v0.14.0.mod',
    ),
    origin(
      name='go-mod-034.zip',
      sha256='98a122c92ad55deef674f6546b4c295ed93d106178dd24ec40449ae33b41037a',
      url='https://proxy.golang.org/golang.org/x/mod/@v/v0.14.0.zip',
    ),
    origin(
      name='go-mod-035.mod',
      sha256='a8dda4340930b80851e97f32bfa6adb86be185a4aeea9fc766a6fe72f127f101',
      url='https://proxy.golang.org/golang.org/x/net/@v/v0.19.0.mod',
    ),
    origin(
      name='go-mod-036.zip',
      sha256='b917252564ae2c4804c298d2952fc1682865330570d187795454a4f785abedc6',
      url='https://proxy.golang.org/golang.org/x/net/@v/v0.19.0.zip',
    ),
    origin(
      name='go-mod-037.mod',
      sha256='700e5db00dd26aa19a17dce5fc552436d60f68c5606c85b821f24c3d6072a151',
      url='https://proxy.golang.org/golang.org/x/sync/@v/v0.5.0.mod',
    ),
    origin(
      name='go-mod-038.zip',
      sha256='9e094c65b153881437ce230b2d2492719d063c8924009631c9025add13056922',
      url='https://proxy.golang.org/golang.org/x/sync/@v/v0.5.0.zip',
    ),
    origin(
      name='go-mod-039.mod',
      sha256='d227b325f621f4ebe28d39ba773ea99b870f393b7c09c34592c365b16dd560de',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.15.0.mod',
    ),
    origin(
      name='go-mod-040.zip',
      sha256='8612eb416c739c3b04ce48dcbe65632c6fbc427031fd981caeceec6410d1e1fc',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.15.0.zip',
    ),
    origin(
      name='go-mod-041.mod',
      sha256='908067e91be85a2ad342fd0c4f54a444549e05c3ec272c475f9e15fa153af868',
      url='https://proxy.golang.org/golang.org/x/tools/@v/v0.16.0.mod',
    ),
    origin(
      name='go-mod-042.zip',
      sha256='83320ec39cdf1ace98655928e91391122f2b8b294aeedf3bf7895ad2144cb28d',
      url='https://proxy.golang.org/golang.org/x/tools/@v/v0.16.0.zip',
    ),
    origin(
      name='go-mod-043.mod',
      sha256='aa5e3ec9bb7b9f681609efac019d9de1a7ba7719248ff1eaa27e78882db3d7f5',
      url='https://proxy.golang.org/golang.org/x/xerrors/@v/v0.0.0-20191204190536-9bdfabe68543.mod',
    ),
    origin(
      name='go-mod-044.mod',
      sha256='21579860a20306fcf43b1bd234d1fba319499c77611b71c05f9bf3ba90dab939',
      url='https://proxy.golang.org/gopkg.in/yaml.v3/@v/v3.0.1.mod',
    ),
    origin(
      name='go-mod-045.zip',
      sha256='aab8fbc4e6300ea08e6afe1caea18a21c90c79f489f52c53e2f20431f1a9a015',
      url='https://proxy.golang.org/gopkg.in/yaml.v3/@v/v3.0.1.zip',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Go module proxy for sing-geoip',
  home_page='https://github.com/SagerNet/sing-geoip',
  license='GPL-3.0-or-later',
)
