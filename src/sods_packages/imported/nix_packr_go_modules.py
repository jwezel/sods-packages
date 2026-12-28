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
go-mod-000.mod cloud.google.com/go/@v/v0.26.0.mod
go-mod-001.mod github.com/!burnt!sushi/toml/@v/v0.3.1.mod
go-mod-002.mod github.com/!one!of!one/xxhash/@v/v1.2.2.mod
go-mod-003.mod github.com/alecthomas/template/@v/v0.0.0-20160405071501-a0175ee3bccc.mod
go-mod-004.mod github.com/alecthomas/units/@v/v0.0.0-20151022065526-2efee857e7cf.mod
go-mod-005.mod github.com/armon/consul-api/@v/v0.0.0-20180202201655-eb2c6b5be1b6.mod
go-mod-006.mod github.com/beorn7/perks/@v/v0.0.0-20180321164747-3a771d992973.mod
go-mod-007.mod github.com/beorn7/perks/@v/v1.0.0.mod
go-mod-008.mod github.com/cespare/xxhash/@v/v1.1.0.mod
go-mod-009.mod github.com/client9/misspell/@v/v0.3.4.mod
go-mod-010.mod github.com/coreos/bbolt/@v/v1.3.2.mod
go-mod-011.mod github.com/coreos/etcd/@v/v3.3.10+incompatible.mod
go-mod-012.mod github.com/coreos/go-etcd/@v/v2.0.0+incompatible.mod
go-mod-013.mod github.com/coreos/go-semver/@v/v0.2.0.mod
go-mod-014.mod github.com/coreos/go-systemd/@v/v0.0.0-20190321100706-95778dfbb74e.mod
go-mod-015.mod github.com/coreos/pkg/@v/v0.0.0-20180928190104-399ea9e2e55f.mod
go-mod-016.mod github.com/cpuguy83/go-md2man/@v/v1.0.10.mod
go-mod-017.mod github.com/cpuguy83/go-md2man/v2/@v/v2.0.0.mod
go-mod-018.mod github.com/davecgh/go-spew/@v/v1.1.0.mod
go-mod-019.mod github.com/davecgh/go-spew/@v/v1.1.1.mod
go-mod-020.mod github.com/dgrijalva/jwt-go/@v/v3.2.0+incompatible.mod
go-mod-021.mod github.com/dgryski/go-sip13/@v/v0.0.0-20181026042036-e10d5fee7954.mod
go-mod-022.mod github.com/fsnotify/fsnotify/@v/v1.4.7.mod
go-mod-023.mod github.com/ghodss/yaml/@v/v1.0.0.mod
go-mod-024.mod github.com/go-kit/kit/@v/v0.8.0.mod
go-mod-025.mod github.com/go-logfmt/logfmt/@v/v0.3.0.mod
go-mod-026.mod github.com/go-logfmt/logfmt/@v/v0.4.0.mod
go-mod-027.mod github.com/go-stack/stack/@v/v1.8.0.mod
go-mod-028.mod github.com/gobuffalo/envy/@v/v1.7.0.mod
go-mod-029.zip github.com/gobuffalo/envy/@v/v1.7.0.zip
go-mod-030.mod github.com/gobuffalo/logger/@v/v1.0.0.mod
go-mod-031.zip github.com/gobuffalo/logger/@v/v1.0.0.zip
go-mod-032.mod github.com/gobuffalo/logger/@v/v1.0.3.mod
go-mod-033.zip github.com/gobuffalo/logger/@v/v1.0.3.zip
go-mod-034.mod github.com/gobuffalo/packd/@v/v0.3.0.mod
go-mod-035.zip github.com/gobuffalo/packd/@v/v0.3.0.zip
go-mod-036.mod github.com/gobuffalo/packd/@v/v1.0.0.mod
go-mod-037.zip github.com/gobuffalo/packd/@v/v1.0.0.zip
go-mod-038.mod github.com/gobuffalo/packr/v2/@v/v2.5.2.mod
go-mod-039.zip github.com/gobuffalo/packr/v2/@v/v2.5.2.zip
go-mod-040.mod github.com/gogo/protobuf/@v/v1.1.1.mod
go-mod-041.mod github.com/gogo/protobuf/@v/v1.2.1.mod
go-mod-042.mod github.com/golang/glog/@v/v0.0.0-20160126235308-23def4e6c14b.mod
go-mod-043.mod github.com/golang/groupcache/@v/v0.0.0-20190129154638-5b532d6fd5ef.mod
go-mod-044.mod github.com/golang/mock/@v/v1.1.1.mod
go-mod-045.mod github.com/golang/protobuf/@v/v1.2.0.mod
go-mod-046.mod github.com/golang/protobuf/@v/v1.3.1.mod
go-mod-047.mod github.com/google/btree/@v/v1.0.0.mod
go-mod-048.mod github.com/google/go-cmp/@v/v0.2.0.mod
go-mod-049.mod github.com/gorilla/websocket/@v/v1.4.0.mod
go-mod-050.mod github.com/grpc-ecosystem/go-grpc-middleware/@v/v1.0.0.mod
go-mod-051.mod github.com/grpc-ecosystem/go-grpc-prometheus/@v/v1.2.0.mod
go-mod-052.mod github.com/grpc-ecosystem/grpc-gateway/@v/v1.9.0.mod
go-mod-053.mod github.com/hashicorp/hcl/@v/v1.0.0.mod
go-mod-054.mod github.com/inconshreveable/mousetrap/@v/v1.0.0.mod
go-mod-055.mod github.com/joho/godotenv/@v/v1.3.0.mod
go-mod-056.zip github.com/joho/godotenv/@v/v1.3.0.zip
go-mod-057.mod github.com/jonboulle/clockwork/@v/v0.1.0.mod
go-mod-058.mod github.com/julienschmidt/httprouter/@v/v1.2.0.mod
go-mod-059.mod github.com/karrick/godirwalk/@v/v1.10.12.mod
go-mod-060.zip github.com/karrick/godirwalk/@v/v1.10.12.zip
go-mod-061.mod github.com/karrick/godirwalk/@v/v1.15.3.mod
go-mod-062.zip github.com/karrick/godirwalk/@v/v1.15.3.zip
go-mod-063.mod github.com/kisielk/errcheck/@v/v1.1.0.mod
go-mod-064.mod github.com/kisielk/gotool/@v/v1.0.0.mod
go-mod-065.mod github.com/konsorten/go-windows-terminal-sequences/@v/v1.0.1.mod
go-mod-066.mod github.com/konsorten/go-windows-terminal-sequences/@v/v1.0.2.mod
go-mod-067.mod github.com/kr/logfmt/@v/v0.0.0-20140226030751-b84e30acd515.mod
go-mod-068.mod github.com/kr/pretty/@v/v0.1.0.mod
go-mod-069.mod github.com/kr/pty/@v/v1.1.1.mod
go-mod-070.mod github.com/kr/text/@v/v0.1.0.mod
go-mod-071.mod github.com/magiconair/properties/@v/v1.8.0.mod
go-mod-072.mod github.com/markbates/errx/@v/v1.1.0.mod
go-mod-073.zip github.com/markbates/errx/@v/v1.1.0.zip
go-mod-074.mod github.com/markbates/oncer/@v/v1.0.0.mod
go-mod-075.zip github.com/markbates/oncer/@v/v1.0.0.zip
go-mod-076.mod github.com/markbates/safe/@v/v1.0.1.mod
go-mod-077.zip github.com/markbates/safe/@v/v1.0.1.zip
go-mod-078.mod github.com/matttproud/golang_protobuf_extensions/@v/v1.0.1.mod
go-mod-079.mod github.com/mitchellh/go-homedir/@v/v1.1.0.mod
go-mod-080.mod github.com/mitchellh/mapstructure/@v/v1.1.2.mod
go-mod-081.mod github.com/mwitkow/go-conntrack/@v/v0.0.0-20161129095857-cc309e4a2223.mod
go-mod-082.mod github.com/oklog/ulid/@v/v1.3.1.mod
go-mod-083.mod github.com/pelletier/go-toml/@v/v1.2.0.mod
go-mod-084.mod github.com/pkg/errors/@v/v0.8.0.mod
go-mod-085.mod github.com/pmezard/go-difflib/@v/v1.0.0.mod
go-mod-086.mod github.com/prometheus/client_golang/@v/v0.9.1.mod
go-mod-087.mod github.com/prometheus/client_golang/@v/v0.9.3.mod
go-mod-088.mod github.com/prometheus/client_model/@v/v0.0.0-20180712105110-5c3871d89910.mod
go-mod-089.mod github.com/prometheus/client_model/@v/v0.0.0-20190129233127-fd36f4220a90.mod
go-mod-090.mod github.com/prometheus/common/@v/v0.0.0-20181113130724-41aa239b4cce.mod
go-mod-091.mod github.com/prometheus/common/@v/v0.4.0.mod
go-mod-092.mod github.com/prometheus/procfs/@v/v0.0.0-20181005140218-185b4288413d.mod
go-mod-093.mod github.com/prometheus/procfs/@v/v0.0.0-20190507164030-5867b95ac084.mod
go-mod-094.mod github.com/prometheus/tsdb/@v/v0.7.1.mod
go-mod-095.mod github.com/rogpeppe/fastuuid/@v/v0.0.0-20150106093220-6724a57986af.mod
go-mod-096.mod github.com/rogpeppe/go-internal/@v/v1.1.0.mod
go-mod-097.mod github.com/rogpeppe/go-internal/@v/v1.3.0.mod
go-mod-098.zip github.com/rogpeppe/go-internal/@v/v1.3.0.zip
go-mod-099.mod github.com/rogpeppe/go-internal/@v/v1.5.2.mod
go-mod-100.zip github.com/rogpeppe/go-internal/@v/v1.5.2.zip
go-mod-101.mod github.com/russross/blackfriday/@v/v1.5.2.mod
go-mod-102.mod github.com/russross/blackfriday/v2/@v/v2.0.1.mod
go-mod-103.mod github.com/shurcoo!l/sanitized_anchor_name/@v/v1.0.0.mod
go-mod-104.mod github.com/sirupsen/logrus/@v/v1.2.0.mod
go-mod-105.mod github.com/sirupsen/logrus/@v/v1.4.2.mod
go-mod-106.zip github.com/sirupsen/logrus/@v/v1.4.2.zip
go-mod-107.mod github.com/soheilhy/cmux/@v/v0.1.4.mod
go-mod-108.mod github.com/spaolacci/murmur3/@v/v0.0.0-20180118202830-f09979ecbc72.mod
go-mod-109.mod github.com/spf13/afero/@v/v1.1.2.mod
go-mod-110.mod github.com/spf13/cast/@v/v1.3.0.mod
go-mod-111.mod github.com/spf13/cobra/@v/v0.0.5.mod
go-mod-112.zip github.com/spf13/cobra/@v/v0.0.5.zip
go-mod-113.mod github.com/spf13/cobra/@v/v0.0.6.mod
go-mod-114.zip github.com/spf13/cobra/@v/v0.0.6.zip
go-mod-115.mod github.com/spf13/jwalterweatherman/@v/v1.0.0.mod
go-mod-116.mod github.com/spf13/pflag/@v/v1.0.3.mod
go-mod-117.zip github.com/spf13/pflag/@v/v1.0.3.zip
go-mod-118.mod github.com/spf13/viper/@v/v1.3.2.mod
go-mod-119.mod github.com/spf13/viper/@v/v1.4.0.mod
go-mod-120.mod github.com/stretchr/objx/@v/v0.1.0.mod
go-mod-121.mod github.com/stretchr/objx/@v/v0.1.1.mod
go-mod-122.mod github.com/stretchr/testify/@v/v1.2.2.mod
go-mod-123.mod github.com/stretchr/testify/@v/v1.3.0.mod
go-mod-124.mod github.com/stretchr/testify/@v/v1.4.0.mod
go-mod-125.mod github.com/stretchr/testify/@v/v1.5.1.mod
go-mod-126.mod github.com/tmc/grpc-websocket-proxy/@v/v0.0.0-20190109142713-0ad062ec5ee5.mod
go-mod-127.mod github.com/ugorji/go/@v/v1.1.4.mod
go-mod-128.mod github.com/ugorji/go/codec/@v/v0.0.0-20181204163529-d75b2dcb6bc8.mod
go-mod-129.mod github.com/xiang90/probing/@v/v0.0.0-20190116061207-43a291ad63a2.mod
go-mod-130.mod github.com/xordataexchange/crypt/@v/v0.0.3-0.20170626215501-b2862e3d0a77.mod
go-mod-131.mod go.etcd.io/bbolt/@v/v1.3.2.mod
go-mod-132.mod go.uber.org/atomic/@v/v1.4.0.mod
go-mod-133.mod go.uber.org/multierr/@v/v1.1.0.mod
go-mod-134.mod go.uber.org/zap/@v/v1.10.0.mod
go-mod-135.mod golang.org/x/crypto/@v/v0.0.0-20180904163835-0709b304e793.mod
go-mod-136.mod golang.org/x/crypto/@v/v0.0.0-20181203042331-505ab145d0a9.mod
go-mod-137.mod golang.org/x/crypto/@v/v0.0.0-20190308221718-c2843e01d9a2.mod
go-mod-138.mod golang.org/x/crypto/@v/v0.0.0-20190621222207-cc06ce4a13d4.mod
go-mod-139.zip golang.org/x/crypto/@v/v0.0.0-20190621222207-cc06ce4a13d4.zip
go-mod-140.mod golang.org/x/crypto/@v/v0.0.0-20191011191535-87dc89f01550.mod
go-mod-141.mod golang.org/x/crypto/@v/v0.0.0-20191122220453-ac88ee75c92c.mod
go-mod-142.zip golang.org/x/crypto/@v/v0.0.0-20191122220453-ac88ee75c92c.zip
go-mod-143.mod golang.org/x/lint/@v/v0.0.0-20181026193005-c67002cb31c3.mod
go-mod-144.mod golang.org/x/lint/@v/v0.0.0-20190313153728-d0100b6bd8b3.mod
go-mod-145.mod golang.org/x/mod/@v/v0.2.0.mod
go-mod-146.mod golang.org/x/net/@v/v0.0.0-20180826012351-8a410e7b638d.mod
go-mod-147.mod golang.org/x/net/@v/v0.0.0-20181114220301-adae6a3d119a.mod
go-mod-148.mod golang.org/x/net/@v/v0.0.0-20181220203305-927f97764cc3.mod
go-mod-149.mod golang.org/x/net/@v/v0.0.0-20190311183353-d8887717615a.mod
go-mod-150.mod golang.org/x/net/@v/v0.0.0-20190404232315-eb5bcb51f2a3.mod
go-mod-151.mod golang.org/x/net/@v/v0.0.0-20190522155817-f3200d17e092.mod
go-mod-152.mod golang.org/x/net/@v/v0.0.0-20190620200207-3b0461eec859.mod
go-mod-153.mod golang.org/x/net/@v/v0.0.0-20200226121028-0de0cce0169b.mod
go-mod-154.mod golang.org/x/oauth2/@v/v0.0.0-20180821212333-d2e6202438be.mod
go-mod-155.mod golang.org/x/sync/@v/v0.0.0-20180314180146-1d60e4601c6f.mod
go-mod-156.mod golang.org/x/sync/@v/v0.0.0-20181108010431-42b317875d0f.mod
go-mod-157.mod golang.org/x/sync/@v/v0.0.0-20181221193216-37e7f081c4d4.mod
go-mod-158.mod golang.org/x/sync/@v/v0.0.0-20190423024810-112230192c58.mod
go-mod-159.zip golang.org/x/sync/@v/v0.0.0-20190423024810-112230192c58.zip
go-mod-160.mod golang.org/x/sync/@v/v0.0.0-20190911185100-cd5d95a43a6e.mod
go-mod-161.zip golang.org/x/sync/@v/v0.0.0-20190911185100-cd5d95a43a6e.zip
go-mod-162.mod golang.org/x/sys/@v/v0.0.0-20180830151530-49385e6e1522.mod
go-mod-163.mod golang.org/x/sys/@v/v0.0.0-20180905080454-ebe1bf3edb33.mod
go-mod-164.mod golang.org/x/sys/@v/v0.0.0-20181107165924-66b7b1311ac8.mod
go-mod-165.mod golang.org/x/sys/@v/v0.0.0-20181116152217-5ac8a444bdc5.mod
go-mod-166.mod golang.org/x/sys/@v/v0.0.0-20181205085412-a5c9d58dba9a.mod
go-mod-167.mod golang.org/x/sys/@v/v0.0.0-20190215142949-d0b11bdaac8a.mod
go-mod-168.mod golang.org/x/sys/@v/v0.0.0-20190412213103-97732733099d.mod
go-mod-169.mod golang.org/x/sys/@v/v0.0.0-20190422165155-953cdadca894.mod
go-mod-170.zip golang.org/x/sys/@v/v0.0.0-20190422165155-953cdadca894.zip
go-mod-171.mod golang.org/x/sys/@v/v0.0.0-20190515120540-06a5c4944438.mod
go-mod-172.zip golang.org/x/sys/@v/v0.0.0-20190515120540-06a5c4944438.zip
go-mod-173.mod golang.org/x/text/@v/v0.3.0.mod
go-mod-174.mod golang.org/x/time/@v/v0.0.0-20190308202827-9d24e82272b4.mod
go-mod-175.mod golang.org/x/tools/@v/v0.0.0-20180221164845-07fd8470d635.mod
go-mod-176.mod golang.org/x/tools/@v/v0.0.0-20190114222345-bf090417da8b.mod
go-mod-177.mod golang.org/x/tools/@v/v0.0.0-20190311212946-11955173bddd.mod
go-mod-178.mod golang.org/x/tools/@v/v0.0.0-20190628153133-6cdbf07be9d0.mod
go-mod-179.mod golang.org/x/tools/@v/v0.0.0-20191119224855-298f0cb1881e.mod
go-mod-180.mod golang.org/x/tools/@v/v0.0.0-20200308013534-11ec41452d41.mod
go-mod-181.zip golang.org/x/tools/@v/v0.0.0-20200308013534-11ec41452d41.zip
go-mod-182.mod golang.org/x/xerrors/@v/v0.0.0-20190717185122-a985d3407aa7.mod
go-mod-183.mod golang.org/x/xerrors/@v/v0.0.0-20191011141410-1b5146add898.mod
go-mod-184.mod golang.org/x/xerrors/@v/v0.0.0-20191204190536-9bdfabe68543.mod
go-mod-185.mod google.golang.org/appengine/@v/v1.1.0.mod
go-mod-186.mod google.golang.org/genproto/@v/v0.0.0-20180817151627-c66870c02cf8.mod
go-mod-187.mod google.golang.org/grpc/@v/v1.19.0.mod
go-mod-188.mod google.golang.org/grpc/@v/v1.21.0.mod
go-mod-189.mod gopkg.in/alecthomas/kingpin.v2/@v/v2.2.6.mod
go-mod-190.mod gopkg.in/check.v1/@v/v0.0.0-20161208181325-20d25e280405.mod
go-mod-191.mod gopkg.in/check.v1/@v/v1.0.0-20180628173108-788fd7840127.mod
go-mod-192.mod gopkg.in/errgo.v2/@v/v2.1.0.mod
go-mod-193.mod gopkg.in/resty.v1/@v/v1.12.0.mod
go-mod-194.mod gopkg.in/yaml.v2/@v/v2.0.0-20170812160011-eb3733d160e7.mod
go-mod-195.mod gopkg.in/yaml.v2/@v/v2.2.1.mod
go-mod-196.mod gopkg.in/yaml.v2/@v/v2.2.2.mod
go-mod-197.mod honnef.co/go/tools/@v/v0.0.0-20190102054323-c2f93a96b099.mod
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

nix_packr_go_modules = package(
  name='packr-go-modules',
  version='2.8.0',
  sources=(
    origin(
      name='go-mod-000.mod',
      sha256='2218a34f20b971bc195216d4195f57520a2acbd85de7fc31acfc440266704c11',
      url='https://proxy.golang.org/cloud.google.com/go/@v/v0.26.0.mod',
    ),
    origin(
      name='go-mod-001.mod',
      sha256='28021b4180a59c3993607a95b18e230dd0bc6bea5242ffe8ea8bbfb4f4f7b4d7',
      url='https://proxy.golang.org/github.com/!burnt!sushi/toml/@v/v0.3.1.mod',
    ),
    origin(
      name='go-mod-002.mod',
      sha256='97b65e32b325125aebe8c37c28709e308c5a1c664e1a77ddf7c4b1b0b96d773b',
      url='https://proxy.golang.org/github.com/!one!of!one/xxhash/@v/v1.2.2.mod',
    ),
    origin(
      name='go-mod-003.mod',
      sha256='c02193cdaff23f70224597390832f568250af384f98dc4378aeb5bf8fec690fc',
      url='https://proxy.golang.org/github.com/alecthomas/template/@v/v0.0.0-20160405071501-a0175ee3bccc.mod',
    ),
    origin(
      name='go-mod-004.mod',
      sha256='3827e93d732af56cc9c1a033f29599c1397330de452bb51663d9891c79982f50',
      url='https://proxy.golang.org/github.com/alecthomas/units/@v/v0.0.0-20151022065526-2efee857e7cf.mod',
    ),
    origin(
      name='go-mod-005.mod',
      sha256='5efec71e3cc865139136973305b438abc97908a545997521b7ed2aa48b1b4dd6',
      url='https://proxy.golang.org/github.com/armon/consul-api/@v/v0.0.0-20180202201655-eb2c6b5be1b6.mod',
    ),
    origin(
      name='go-mod-006.mod',
      sha256='cc4d1faad75965fa69eb13120bf956827719005ff3ecdc704b36fb58fb1fd16e',
      url='https://proxy.golang.org/github.com/beorn7/perks/@v/v0.0.0-20180321164747-3a771d992973.mod',
    ),
    origin(
      name='go-mod-007.mod',
      sha256='c0dc6e5b72a5cd23c6f76390a1efca27e568b9b94f3cabe5df35a4fa61862484',
      url='https://proxy.golang.org/github.com/beorn7/perks/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-008.mod',
      sha256='9ae45651a15a665cda784dba0316a0043aa1996598e6efbb91c1b09361be51a5',
      url='https://proxy.golang.org/github.com/cespare/xxhash/@v/v1.1.0.mod',
    ),
    origin(
      name='go-mod-009.mod',
      sha256='d1bc362dddd96fb3a43ed4b92aaab70aa6c7ef5a500d7f09564e3eb24abcf0b8',
      url='https://proxy.golang.org/github.com/client9/misspell/@v/v0.3.4.mod',
    ),
    origin(
      name='go-mod-010.mod',
      sha256='2bff1d1a12e1bb173e39d388e039c5a4a2b3127badafde8ad21075fafcb60940',
      url='https://proxy.golang.org/github.com/coreos/bbolt/@v/v1.3.2.mod',
    ),
    origin(
      name='go-mod-011.mod',
      sha256='7345b550456cb8551fc999dd4a4128ca4a823bdc9a67b6b7f60267d000c4ff43',
      url='https://proxy.golang.org/github.com/coreos/etcd/@v/v3.3.10+incompatible.mod',
    ),
    origin(
      name='go-mod-012.mod',
      sha256='ce5dbfc6b0bbe58bf0e4b6689a085c9eda5f65bca3156c74ecdf37ea0c3d52b5',
      url='https://proxy.golang.org/github.com/coreos/go-etcd/@v/v2.0.0+incompatible.mod',
    ),
    origin(
      name='go-mod-013.mod',
      sha256='ee50112db8a41c9d7c852cb88ea4a087f21d68e367a8f76ad6ee0fb79ac6bd1c',
      url='https://proxy.golang.org/github.com/coreos/go-semver/@v/v0.2.0.mod',
    ),
    origin(
      name='go-mod-014.mod',
      sha256='dceb172eab082cca6a93107d9fbdde58e1d213fcab1bb81277c58da738177dcd',
      url='https://proxy.golang.org/github.com/coreos/go-systemd/@v/v0.0.0-20190321100706-95778dfbb74e.mod',
    ),
    origin(
      name='go-mod-015.mod',
      sha256='de9c7cc27ab754a735823fcb5dc083feee901b0eec50497db4d86deb49c16421',
      url='https://proxy.golang.org/github.com/coreos/pkg/@v/v0.0.0-20180928190104-399ea9e2e55f.mod',
    ),
    origin(
      name='go-mod-016.mod',
      sha256='4a33897101042f28aa8629049778b434165424b981c80891bba44291e7d8ee69',
      url='https://proxy.golang.org/github.com/cpuguy83/go-md2man/@v/v1.0.10.mod',
    ),
    origin(
      name='go-mod-017.mod',
      sha256='9fdffae95a612bcbaac3119d0e7eeaffb2fbffc933c39c493b1979f6a8999aaa',
      url='https://proxy.golang.org/github.com/cpuguy83/go-md2man/v2/@v/v2.0.0.mod',
    ),
    origin(
      name='go-mod-018.mod',
      sha256='bcb29393251237b79a17b6c19bf29134f43e8f438c3198988fcd461a1cdf05cc',
      url='https://proxy.golang.org/github.com/davecgh/go-spew/@v/v1.1.0.mod',
    ),
    origin(
      name='go-mod-019.mod',
      sha256='bcb29393251237b79a17b6c19bf29134f43e8f438c3198988fcd461a1cdf05cc',
      url='https://proxy.golang.org/github.com/davecgh/go-spew/@v/v1.1.1.mod',
    ),
    origin(
      name='go-mod-020.mod',
      sha256='6b196a07ed67358f012b73ab67c9b74959a47a0f8d2be25df73cea03cc83539d',
      url='https://proxy.golang.org/github.com/dgrijalva/jwt-go/@v/v3.2.0+incompatible.mod',
    ),
    origin(
      name='go-mod-021.mod',
      sha256='cdf8aa7ff101d3a769b3d0fc9e05a4c128e33ac69cf02486b5c19c80c28e7077',
      url='https://proxy.golang.org/github.com/dgryski/go-sip13/@v/v0.0.0-20181026042036-e10d5fee7954.mod',
    ),
    origin(
      name='go-mod-022.mod',
      sha256='ea2d0a6a0e84f5d39d0c05711a55dafb1d56a974a1a9187fb24e8657196c5454',
      url='https://proxy.golang.org/github.com/fsnotify/fsnotify/@v/v1.4.7.mod',
    ),
    origin(
      name='go-mod-023.mod',
      sha256='78a1ae1e7f0cdb8547e903fd0aeda6d3d67a18a63e0bd19bfb4b689184410bcc',
      url='https://proxy.golang.org/github.com/ghodss/yaml/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-024.mod',
      sha256='807c52d36bed2dbf7c6dc993567a386e6bd1307396a335ef2ef9ec8ce7b5c2db',
      url='https://proxy.golang.org/github.com/go-kit/kit/@v/v0.8.0.mod',
    ),
    origin(
      name='go-mod-025.mod',
      sha256='79398bccbcbc130ad00f98a99ce69ffe5cacc3458bf4d332f1589bf99babd948',
      url='https://proxy.golang.org/github.com/go-logfmt/logfmt/@v/v0.3.0.mod',
    ),
    origin(
      name='go-mod-026.mod',
      sha256='496161c9b253bfd71dfdb40233c322786d55e9e42953785c3be4838983fe7e79',
      url='https://proxy.golang.org/github.com/go-logfmt/logfmt/@v/v0.4.0.mod',
    ),
    origin(
      name='go-mod-027.mod',
      sha256='591552a7ca5f4351d9bef6b868f2d85a61ea028271442581f5f487dced196129',
      url='https://proxy.golang.org/github.com/go-stack/stack/@v/v1.8.0.mod',
    ),
    origin(
      name='go-mod-028.mod',
      sha256='2f0b1e8c2fcd8385b685b1fc0748cfe8bb655cdb8f0106343521f0db1f150eec',
      url='https://proxy.golang.org/github.com/gobuffalo/envy/@v/v1.7.0.mod',
    ),
    origin(
      name='go-mod-029.zip',
      sha256='46f9f290cd8415de5779b76cc18e5622ab655c2ac2eab85f3b671e7d8cea929c',
      url='https://proxy.golang.org/github.com/gobuffalo/envy/@v/v1.7.0.zip',
    ),
    origin(
      name='go-mod-030.mod',
      sha256='91a914e49b8f0f9c11d00b15b8558ca5ea02dbfc3218a5e0682d46aabe81b73d',
      url='https://proxy.golang.org/github.com/gobuffalo/logger/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-031.zip',
      sha256='921190d7a4f6bc6f01c87c3a6131259223d0bfdfbb29b79c6ed5993ca9149ca6',
      url='https://proxy.golang.org/github.com/gobuffalo/logger/@v/v1.0.0.zip',
    ),
    origin(
      name='go-mod-032.mod',
      sha256='4a23f948efec29fc046b52d2b6d4da7365ca9486f9e42e7b3be292939ef2fb0b',
      url='https://proxy.golang.org/github.com/gobuffalo/logger/@v/v1.0.3.mod',
    ),
    origin(
      name='go-mod-033.zip',
      sha256='49ba0f81f741519c48cc39a8fc2f0db4e4fe49873d4a98c75c584d2170c6003c',
      url='https://proxy.golang.org/github.com/gobuffalo/logger/@v/v1.0.3.zip',
    ),
    origin(
      name='go-mod-034.mod',
      sha256='67f72c068467c2cc00c13adb179a70bd75c46137796e6a661b7327a2e82a72aa',
      url='https://proxy.golang.org/github.com/gobuffalo/packd/@v/v0.3.0.mod',
    ),
    origin(
      name='go-mod-035.zip',
      sha256='c7a9263fd464b9f5629bf161521f420b2c40f7780ed6a9ce88184dc4136787a5',
      url='https://proxy.golang.org/github.com/gobuffalo/packd/@v/v0.3.0.zip',
    ),
    origin(
      name='go-mod-036.mod',
      sha256='8758a2f544a638acd040de22ca115934bc2439443e39fdb3b501708294d837fc',
      url='https://proxy.golang.org/github.com/gobuffalo/packd/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-037.zip',
      sha256='02fc94086c35eca0b2e0b7e12eb858309151f5bb15020b00f2119a9a67df1527',
      url='https://proxy.golang.org/github.com/gobuffalo/packd/@v/v1.0.0.zip',
    ),
    origin(
      name='go-mod-038.mod',
      sha256='009c92b5255d8fd6c2c3b350c20ef09e10df9108bb6b8c2ae6e63ed493e1de50',
      url='https://proxy.golang.org/github.com/gobuffalo/packr/v2/@v/v2.5.2.mod',
    ),
    origin(
      name='go-mod-039.zip',
      sha256='d422c2d8ec1b3df9a8913b3077abe0c49eb9e9070bb3d6de457c4a20274e7650',
      url='https://proxy.golang.org/github.com/gobuffalo/packr/v2/@v/v2.5.2.zip',
    ),
    origin(
      name='go-mod-040.mod',
      sha256='ffc140935ea14be7245f05cc8206e4933a4620965a7ee1108d253564f984026a',
      url='https://proxy.golang.org/github.com/gogo/protobuf/@v/v1.1.1.mod',
    ),
    origin(
      name='go-mod-041.mod',
      sha256='103195f5574e46554bae783769ac46e87745607adfd93b82e05269d27d05d858',
      url='https://proxy.golang.org/github.com/gogo/protobuf/@v/v1.2.1.mod',
    ),
    origin(
      name='go-mod-042.mod',
      sha256='9c9bafc0f52905afaa7164858b3a01a0cc3dc07da23030177ce487f727438958',
      url='https://proxy.golang.org/github.com/golang/glog/@v/v0.0.0-20160126235308-23def4e6c14b.mod',
    ),
    origin(
      name='go-mod-043.mod',
      sha256='5117e2bb86f1cc7cc7489f9f2580fa17b2ef1e3a0a346bf64ed8063ca7b87663',
      url='https://proxy.golang.org/github.com/golang/groupcache/@v/v0.0.0-20190129154638-5b532d6fd5ef.mod',
    ),
    origin(
      name='go-mod-044.mod',
      sha256='5c47c4f981ac63d37f1308647a20d75a148eb2a8f9cc0e7531f030afd0b229e0',
      url='https://proxy.golang.org/github.com/golang/mock/@v/v1.1.1.mod',
    ),
    origin(
      name='go-mod-045.mod',
      sha256='c0a2031bf277087749d8ccc432449f6b1375787eac8641dd2f930074231aafb4',
      url='https://proxy.golang.org/github.com/golang/protobuf/@v/v1.2.0.mod',
    ),
    origin(
      name='go-mod-046.mod',
      sha256='c0a2031bf277087749d8ccc432449f6b1375787eac8641dd2f930074231aafb4',
      url='https://proxy.golang.org/github.com/golang/protobuf/@v/v1.3.1.mod',
    ),
    origin(
      name='go-mod-047.mod',
      sha256='cf12f487b0c289aca69d62b38fb224ec7ace357f1273da1f5fa578e991aa09a2',
      url='https://proxy.golang.org/github.com/google/btree/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-048.mod',
      sha256='9c2736ea2c03fb1d94b2a1d496aa1a51726c764f158b9f6cde1d7465fc90f412',
      url='https://proxy.golang.org/github.com/google/go-cmp/@v/v0.2.0.mod',
    ),
    origin(
      name='go-mod-049.mod',
      sha256='226ab52ae83ee16301f1552e384c3486eb0243b3451cb4c9b07aa9c01550e556',
      url='https://proxy.golang.org/github.com/gorilla/websocket/@v/v1.4.0.mod',
    ),
    origin(
      name='go-mod-050.mod',
      sha256='916efdd5c8428aec35bf43d32edf59b7e37f45e2fa31c2f3685647af90c4d9c6',
      url='https://proxy.golang.org/github.com/grpc-ecosystem/go-grpc-middleware/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-051.mod',
      sha256='0e04992f863403963baeb57661790fd94c5a355da028018ca6cd32d40216353a',
      url='https://proxy.golang.org/github.com/grpc-ecosystem/go-grpc-prometheus/@v/v1.2.0.mod',
    ),
    origin(
      name='go-mod-052.mod',
      sha256='0f4448ca90b2e405302f71531fec4b42df6f60bd77e5031a389419b62561ca48',
      url='https://proxy.golang.org/github.com/grpc-ecosystem/grpc-gateway/@v/v1.9.0.mod',
    ),
    origin(
      name='go-mod-053.mod',
      sha256='fac460d825e664e7816119912140e10ec08bdc48b07cd4a00736cc8a657a1bbb',
      url='https://proxy.golang.org/github.com/hashicorp/hcl/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-054.mod',
      sha256='391daebc93b0df9bb89a89b14bfa60268d9eb9e27623ec415041abababdd005c',
      url='https://proxy.golang.org/github.com/inconshreveable/mousetrap/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-055.mod',
      sha256='e711b6177082ae350fc8c4ee3a06b67e2553d11752c6e803ae59106ea56f3a8f',
      url='https://proxy.golang.org/github.com/joho/godotenv/@v/v1.3.0.mod',
    ),
    origin(
      name='go-mod-056.zip',
      sha256='acef5a394fbd1193f52d0d19690b0bfe82728d18dd3bf67730dc5031c22d563f',
      url='https://proxy.golang.org/github.com/joho/godotenv/@v/v1.3.0.zip',
    ),
    origin(
      name='go-mod-057.mod',
      sha256='3cc31801c6bfe4b6c50f1db00f27f7363d64372536eb80c4b7ad9dcf8c9fb6e0',
      url='https://proxy.golang.org/github.com/jonboulle/clockwork/@v/v0.1.0.mod',
    ),
    origin(
      name='go-mod-058.mod',
      sha256='91419d7ed83ae8ed754f26db1570f05b97ff6a615fbc91cb7fe8148af567fb25',
      url='https://proxy.golang.org/github.com/julienschmidt/httprouter/@v/v1.2.0.mod',
    ),
    origin(
      name='go-mod-059.mod',
      sha256='78bab1bb6f2e42534cefb0206e9a3d127f2302f89f3501b6af8daa6fbceb30ff',
      url='https://proxy.golang.org/github.com/karrick/godirwalk/@v/v1.10.12.mod',
    ),
    origin(
      name='go-mod-060.zip',
      sha256='4bc3169b0b288c99db0873263944762e86019d8ccd4486ca7b8a51b2c9903535',
      url='https://proxy.golang.org/github.com/karrick/godirwalk/@v/v1.10.12.zip',
    ),
    origin(
      name='go-mod-061.mod',
      sha256='5711f0938bb4b35ede6309553f8a551306241252a650ec0771aa0e50821c2de7',
      url='https://proxy.golang.org/github.com/karrick/godirwalk/@v/v1.15.3.mod',
    ),
    origin(
      name='go-mod-062.zip',
      sha256='a7099c82b9234974923c6a359afae61e4dde72251fff14023c9258792d9ebde2',
      url='https://proxy.golang.org/github.com/karrick/godirwalk/@v/v1.15.3.zip',
    ),
    origin(
      name='go-mod-063.mod',
      sha256='2d5d11bc9682e4c2cdddc8b958174daaab6a7b44f2c76840c7c9760fbd9a2422',
      url='https://proxy.golang.org/github.com/kisielk/errcheck/@v/v1.1.0.mod',
    ),
    origin(
      name='go-mod-064.mod',
      sha256='77aca7bffc0ec29fc9f088d5962ab3128f405d7b10c7ceb9693ff7a08958955d',
      url='https://proxy.golang.org/github.com/kisielk/gotool/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-065.mod',
      sha256='6b69dafd3cf64d7b57e978848a7e271a2be0a04d9a2564dd2556491d27d0a034',
      url='https://proxy.golang.org/github.com/konsorten/go-windows-terminal-sequences/@v/v1.0.1.mod',
    ),
    origin(
      name='go-mod-066.mod',
      sha256='6b69dafd3cf64d7b57e978848a7e271a2be0a04d9a2564dd2556491d27d0a034',
      url='https://proxy.golang.org/github.com/konsorten/go-windows-terminal-sequences/@v/v1.0.2.mod',
    ),
    origin(
      name='go-mod-067.mod',
      sha256='eea467153d80336f6174d40d1ca022618c4f3b93610fd62040929ffe009ba9a6',
      url='https://proxy.golang.org/github.com/kr/logfmt/@v/v0.0.0-20140226030751-b84e30acd515.mod',
    ),
    origin(
      name='go-mod-068.mod',
      sha256='e3d5d46d2f6ac94a666a54b5e867ec16bf199d9f4b700827cd731607efdd109a',
      url='https://proxy.golang.org/github.com/kr/pretty/@v/v0.1.0.mod',
    ),
    origin(
      name='go-mod-069.mod',
      sha256='6da4c9c7364446894e5ef877e19f985cd51d671ce6e8f4ca87862b449f6dd7f6',
      url='https://proxy.golang.org/github.com/kr/pty/@v/v1.1.1.mod',
    ),
    origin(
      name='go-mod-070.mod',
      sha256='2fba9529e5c13dde62f371ef7383baf04d7132501dac6aa08e910f9ec0bf85c5',
      url='https://proxy.golang.org/github.com/kr/text/@v/v0.1.0.mod',
    ),
    origin(
      name='go-mod-071.mod',
      sha256='35efa2ae85f0695cde76b16b32da95d9833cb1299c959a7e089ec207cb0ef6cd',
      url='https://proxy.golang.org/github.com/magiconair/properties/@v/v1.8.0.mod',
    ),
    origin(
      name='go-mod-072.mod',
      sha256='c388850d2980d6addb2c4765129dbb24177f21976459f3f181d44c1064ad658f',
      url='https://proxy.golang.org/github.com/markbates/errx/@v/v1.1.0.mod',
    ),
    origin(
      name='go-mod-073.zip',
      sha256='0a7d5825780c1b82041eb4f574d18c2630cf5019c8c64f022122c0f8b63daef0',
      url='https://proxy.golang.org/github.com/markbates/errx/@v/v1.1.0.zip',
    ),
    origin(
      name='go-mod-074.mod',
      sha256='bb333a3bbe1e5d36faaf966a79ede08b8682a3197e67411ba8bfb22333f17ba3',
      url='https://proxy.golang.org/github.com/markbates/oncer/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-075.zip',
      sha256='9a774885bfa4c9a96c438fdb51768833e1c7003f35cd27961137ff4096b1a764',
      url='https://proxy.golang.org/github.com/markbates/oncer/@v/v1.0.0.zip',
    ),
    origin(
      name='go-mod-076.mod',
      sha256='8bd23c2c81af302e7f8033e66bb4baa04f130a255f4ae899cc7bb0381ad64581',
      url='https://proxy.golang.org/github.com/markbates/safe/@v/v1.0.1.mod',
    ),
    origin(
      name='go-mod-077.zip',
      sha256='d5a98e8242318d4e88844ddbbfebe91f67f41e5aa1f6a96a58fa2fa94e0ae9ef',
      url='https://proxy.golang.org/github.com/markbates/safe/@v/v1.0.1.zip',
    ),
    origin(
      name='go-mod-078.mod',
      sha256='5c9c0086b9b2eb6dc9f27ba1d33b28a66463fe30c2f876ff05b7c848e779ea77',
      url='https://proxy.golang.org/github.com/matttproud/golang_protobuf_extensions/@v/v1.0.1.mod',
    ),
    origin(
      name='go-mod-079.mod',
      sha256='ec2c40e2ac86bdd92d64a25589ddeef65227789a8f428bede86bdc42064f60f1',
      url='https://proxy.golang.org/github.com/mitchellh/go-homedir/@v/v1.1.0.mod',
    ),
    origin(
      name='go-mod-080.mod',
      sha256='055d5021707f59ba5afbd003e4da4e7fc6e7b0dafbcad5a5962615607e872949',
      url='https://proxy.golang.org/github.com/mitchellh/mapstructure/@v/v1.1.2.mod',
    ),
    origin(
      name='go-mod-081.mod',
      sha256='3f15a518f37228f2d08c6b43762d43869a5ab8ae7ba3b5124bf961035e71cc18',
      url='https://proxy.golang.org/github.com/mwitkow/go-conntrack/@v/v0.0.0-20161129095857-cc309e4a2223.mod',
    ),
    origin(
      name='go-mod-082.mod',
      sha256='03af0e0ae87c3a091d5151b21d4f1281dee79dee02f0755a3ceb1126759a5884',
      url='https://proxy.golang.org/github.com/oklog/ulid/@v/v1.3.1.mod',
    ),
    origin(
      name='go-mod-083.mod',
      sha256='c525a6b48694284056296c0c531e5c7375a61126ee8f19e281a6cc8f1c6aa83f',
      url='https://proxy.golang.org/github.com/pelletier/go-toml/@v/v1.2.0.mod',
    ),
    origin(
      name='go-mod-084.mod',
      sha256='df28c6a823f181d76179697177c0c5943c6ffb38f3c10b2dc53be360ee7d4589',
      url='https://proxy.golang.org/github.com/pkg/errors/@v/v0.8.0.mod',
    ),
    origin(
      name='go-mod-085.mod',
      sha256='74b2e766eb215377864d587badf57e95521f692d2a7860b3c7759093f9c9bec2',
      url='https://proxy.golang.org/github.com/pmezard/go-difflib/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-086.mod',
      sha256='aa78fc9a1301ae94f44703846ddddf254defec30356e3f1300bbb4db0eb3db65',
      url='https://proxy.golang.org/github.com/prometheus/client_golang/@v/v0.9.1.mod',
    ),
    origin(
      name='go-mod-087.mod',
      sha256='c141e4966bd2b889ded00227868da4794c7741ada600b197c2f2940fc19bafed',
      url='https://proxy.golang.org/github.com/prometheus/client_golang/@v/v0.9.3.mod',
    ),
    origin(
      name='go-mod-088.mod',
      sha256='9ecd481d10e3f3b86ba0755986a85852028b86f2ba597965d3d3672b2f2fb738',
      url='https://proxy.golang.org/github.com/prometheus/client_model/@v/v0.0.0-20180712105110-5c3871d89910.mod',
    ),
    origin(
      name='go-mod-089.mod',
      sha256='8ae247f8b1ced742fbc4aa7ebc6b6c935172eaafa61a2be52ba0bd41286db031',
      url='https://proxy.golang.org/github.com/prometheus/client_model/@v/v0.0.0-20190129233127-fd36f4220a90.mod',
    ),
    origin(
      name='go-mod-090.mod',
      sha256='050cb1c50ab73cd5b3a784564c52de4d5d37a613e7e5bc748e7c6f5f2497c295',
      url='https://proxy.golang.org/github.com/prometheus/common/@v/v0.0.0-20181113130724-41aa239b4cce.mod',
    ),
    origin(
      name='go-mod-091.mod',
      sha256='aad8503b85be2616008ba40f3e63277fc9653bd9c148c3d510000f173a16bdba',
      url='https://proxy.golang.org/github.com/prometheus/common/@v/v0.4.0.mod',
    ),
    origin(
      name='go-mod-092.mod',
      sha256='52ded709607588200eff4bcfbd61fce32bb0c3f0efdd32d846e3ea150b196352',
      url='https://proxy.golang.org/github.com/prometheus/procfs/@v/v0.0.0-20181005140218-185b4288413d.mod',
    ),
    origin(
      name='go-mod-093.mod',
      sha256='28218c2e5063d74fabb5b62d160b133b1634761922ed7a0e7372144aab4b7f75',
      url='https://proxy.golang.org/github.com/prometheus/procfs/@v/v0.0.0-20190507164030-5867b95ac084.mod',
    ),
    origin(
      name='go-mod-094.mod',
      sha256='4368a03c6bbf22cb34ac94c1f2a336add6261af09e1bff75aedf9cf306819073',
      url='https://proxy.golang.org/github.com/prometheus/tsdb/@v/v0.7.1.mod',
    ),
    origin(
      name='go-mod-095.mod',
      sha256='cc8ce64bb7829b9cd74bf1d8a90beb116fdd7b943a3bbff484ceab0a35c829b1',
      url='https://proxy.golang.org/github.com/rogpeppe/fastuuid/@v/v0.0.0-20150106093220-6724a57986af.mod',
    ),
    origin(
      name='go-mod-096.mod',
      sha256='33b55e839b0754283c3eeec1f33e16cc66432dffb8b8a96d24f536d01e51495b',
      url='https://proxy.golang.org/github.com/rogpeppe/go-internal/@v/v1.1.0.mod',
    ),
    origin(
      name='go-mod-097.mod',
      sha256='33b55e839b0754283c3eeec1f33e16cc66432dffb8b8a96d24f536d01e51495b',
      url='https://proxy.golang.org/github.com/rogpeppe/go-internal/@v/v1.3.0.mod',
    ),
    origin(
      name='go-mod-098.zip',
      sha256='191b95c35d85a5683cee6e303a08b4d103bf9de9ececdc6904f21ed90c094b0a',
      url='https://proxy.golang.org/github.com/rogpeppe/go-internal/@v/v1.3.0.zip',
    ),
    origin(
      name='go-mod-099.mod',
      sha256='d366a7abaa7ee841c328145c3481619e6e11419372021edcfce60016f7177eb6',
      url='https://proxy.golang.org/github.com/rogpeppe/go-internal/@v/v1.5.2.mod',
    ),
    origin(
      name='go-mod-100.zip',
      sha256='2d947e49464c72f5c8e8b6bcdfb17e8d3230ff62fee0a0cd902006bb93fe1b71',
      url='https://proxy.golang.org/github.com/rogpeppe/go-internal/@v/v1.5.2.zip',
    ),
    origin(
      name='go-mod-101.mod',
      sha256='2036aefa7512c6112be422e3a0de51a8b31d9c7a37103fc5fec0326f04db0901',
      url='https://proxy.golang.org/github.com/russross/blackfriday/@v/v1.5.2.mod',
    ),
    origin(
      name='go-mod-102.mod',
      sha256='c39547cce6e866e8cfa395d2937bce30801cd07f0b901c2133248f1fba12f58d',
      url='https://proxy.golang.org/github.com/russross/blackfriday/v2/@v/v2.0.1.mod',
    ),
    origin(
      name='go-mod-103.mod',
      sha256='18887f766f60a925371e5c4d6629957d5eaded191d950c3ce9abfd7b45d832fc',
      url='https://proxy.golang.org/github.com/shurcoo!l/sanitized_anchor_name/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-104.mod',
      sha256='d67049652749abc6560f22dee3a27aab795a32ee2c7e078a54615a61b7abb99b',
      url='https://proxy.golang.org/github.com/sirupsen/logrus/@v/v1.2.0.mod',
    ),
    origin(
      name='go-mod-105.mod',
      sha256='6c6bbbca5fad7ea9b863d9ec99c30caa77805785405b21e70d75783b5194c678',
      url='https://proxy.golang.org/github.com/sirupsen/logrus/@v/v1.4.2.mod',
    ),
    origin(
      name='go-mod-106.zip',
      sha256='9a8e55830261a4b1c9350d7c45db029c8586c0b2d934d1224cde469425031edd',
      url='https://proxy.golang.org/github.com/sirupsen/logrus/@v/v1.4.2.zip',
    ),
    origin(
      name='go-mod-107.mod',
      sha256='d6fb3ba9e76d7a5060b0a20e4b7c564ef0b1decffa0508402849b15ecb702643',
      url='https://proxy.golang.org/github.com/soheilhy/cmux/@v/v0.1.4.mod',
    ),
    origin(
      name='go-mod-108.mod',
      sha256='55565ffdc59d315a952774815afa98668ab9011e8cc11e35be5243e63a23260d',
      url='https://proxy.golang.org/github.com/spaolacci/murmur3/@v/v0.0.0-20180118202830-f09979ecbc72.mod',
    ),
    origin(
      name='go-mod-109.mod',
      sha256='3c2451ccc342126229563ab7fcc3ccc373ed8247eb2c5c96886ef460cad10f80',
      url='https://proxy.golang.org/github.com/spf13/afero/@v/v1.1.2.mod',
    ),
    origin(
      name='go-mod-110.mod',
      sha256='b98f2c1774e0b7c0c5747531a6a0c6c8c25a37cf397ff05f1971bbdd97d52fae',
      url='https://proxy.golang.org/github.com/spf13/cast/@v/v1.3.0.mod',
    ),
    origin(
      name='go-mod-111.mod',
      sha256='82d89007f59338bc92ced92fb1f84d8f15d13fd53acab195b07f9e1bf23cbf7b',
      url='https://proxy.golang.org/github.com/spf13/cobra/@v/v0.0.5.mod',
    ),
    origin(
      name='go-mod-112.zip',
      sha256='6c6739f11d69fa1e5b60ba1e04529f355f8a30e1aa2b137ba26260de8fa7a647',
      url='https://proxy.golang.org/github.com/spf13/cobra/@v/v0.0.5.zip',
    ),
    origin(
      name='go-mod-113.mod',
      sha256='28672d90780ab3bf69af193c5d552a49bc3f409b54529b5f6a19bca5255e0782',
      url='https://proxy.golang.org/github.com/spf13/cobra/@v/v0.0.6.mod',
    ),
    origin(
      name='go-mod-114.zip',
      sha256='345bc092d270e43b33bca3838fb8e6d34bb7e30c710c1cbef4c9990439ec2751',
      url='https://proxy.golang.org/github.com/spf13/cobra/@v/v0.0.6.zip',
    ),
    origin(
      name='go-mod-115.mod',
      sha256='4aae64f76139b7a48f9c95d3fcd72c3a272ed9236654695c5263020a2d75ddf2',
      url='https://proxy.golang.org/github.com/spf13/jwalterweatherman/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-116.mod',
      sha256='c0119b5dfbbf3c0cb02b168ce0fcc19e7edefa73c9844c4609ebcb57f4394d14',
      url='https://proxy.golang.org/github.com/spf13/pflag/@v/v1.0.3.mod',
    ),
    origin(
      name='go-mod-117.zip',
      sha256='0fdedc57f66d3daa0cdd25f591a70ef348d0d7b5dd5ffe3c8e707e7cfd42c366',
      url='https://proxy.golang.org/github.com/spf13/pflag/@v/v1.0.3.zip',
    ),
    origin(
      name='go-mod-118.mod',
      sha256='4ad55df1704e82925cb8db5bdc3c90137e052bfacca829ff7c15c58b521436f8',
      url='https://proxy.golang.org/github.com/spf13/viper/@v/v1.3.2.mod',
    ),
    origin(
      name='go-mod-119.mod',
      sha256='5f4c3be9535a24f9381946ac2c1649cd45e25f6f10af951c83aaf1e704862b95',
      url='https://proxy.golang.org/github.com/spf13/viper/@v/v1.4.0.mod',
    ),
    origin(
      name='go-mod-120.mod',
      sha256='1350354d52d2287a62336ecc0d56232d4c47699af9bba49c67c2b48254da98f1',
      url='https://proxy.golang.org/github.com/stretchr/objx/@v/v0.1.0.mod',
    ),
    origin(
      name='go-mod-121.mod',
      sha256='1350354d52d2287a62336ecc0d56232d4c47699af9bba49c67c2b48254da98f1',
      url='https://proxy.golang.org/github.com/stretchr/objx/@v/v0.1.1.mod',
    ),
    origin(
      name='go-mod-122.mod',
      sha256='4ab463f68c370041f950c10cab5104903d4598c50cf824f9aad1b7b7f69255af',
      url='https://proxy.golang.org/github.com/stretchr/testify/@v/v1.2.2.mod',
    ),
    origin(
      name='go-mod-123.mod',
      sha256='ab063d5154a8e8730bced4c52698e5770eb50bfae347bebc35eca488b8e3f6e3',
      url='https://proxy.golang.org/github.com/stretchr/testify/@v/v1.3.0.mod',
    ),
    origin(
      name='go-mod-124.mod',
      sha256='6b0c7b71030d4fc55d4e6e6e24c0bfc025621341f76141e3aec0044c4ce89950',
      url='https://proxy.golang.org/github.com/stretchr/testify/@v/v1.4.0.mod',
    ),
    origin(
      name='go-mod-125.mod',
      sha256='e3a11c2a6c5fe06f8a221e7289684917ac49ad01233f81b51c8360773707e700',
      url='https://proxy.golang.org/github.com/stretchr/testify/@v/v1.5.1.mod',
    ),
    origin(
      name='go-mod-126.mod',
      sha256='dfbb7dd33d983c465d37c72dae6f7d96510e8fe54f58b53e3b67052265d948e6',
      url='https://proxy.golang.org/github.com/tmc/grpc-websocket-proxy/@v/v0.0.0-20190109142713-0ad062ec5ee5.mod',
    ),
    origin(
      name='go-mod-127.mod',
      sha256='589755ca0a0dfdd389daa16e82b4c6c0ec938d3e08b00ab6145547e3628da45c',
      url='https://proxy.golang.org/github.com/ugorji/go/@v/v1.1.4.mod',
    ),
    origin(
      name='go-mod-128.mod',
      sha256='e54851d2dbeb11e8380dae748cea36e232fdc9118d13f5b99cd9ce8efeaa27c7',
      url='https://proxy.golang.org/github.com/ugorji/go/codec/@v/v0.0.0-20181204163529-d75b2dcb6bc8.mod',
    ),
    origin(
      name='go-mod-129.mod',
      sha256='0a99bbebf28ac2db075cc89afba745ee3135f432174f6c9b069014b83c5542d3',
      url='https://proxy.golang.org/github.com/xiang90/probing/@v/v0.0.0-20190116061207-43a291ad63a2.mod',
    ),
    origin(
      name='go-mod-130.mod',
      sha256='e9ffe9571c6cf34efe9d935e164a1ecc3715c85e6df7c0266789cfb3ddea4582',
      url='https://proxy.golang.org/github.com/xordataexchange/crypt/@v/v0.0.3-0.20170626215501-b2862e3d0a77.mod',
    ),
    origin(
      name='go-mod-131.mod',
      sha256='b2240d987ddb363cfd9f93c9ed53f9af5f4d79f00e59113c8375afc1b91c4b6f',
      url='https://proxy.golang.org/go.etcd.io/bbolt/@v/v1.3.2.mod',
    ),
    origin(
      name='go-mod-132.mod',
      sha256='dcff3098f14452022e7a84a52624be8082b87728f8ccf0baad7e06a3a285f3b7',
      url='https://proxy.golang.org/go.uber.org/atomic/@v/v1.4.0.mod',
    ),
    origin(
      name='go-mod-133.mod',
      sha256='ff6c97e57138fc150113ae9431c1dbb64827186cb6af4a78dba70d369d081aac',
      url='https://proxy.golang.org/go.uber.org/multierr/@v/v1.1.0.mod',
    ),
    origin(
      name='go-mod-134.mod',
      sha256='e28ef1b76ac60f1897f36c50e704fc28c1283d59ae39b0c7dde6878e5cd4bdd6',
      url='https://proxy.golang.org/go.uber.org/zap/@v/v1.10.0.mod',
    ),
    origin(
      name='go-mod-135.mod',
      sha256='5d01144d948412591d8f11d49f7a74fadace58e12d7366cf0af992147e52486d',
      url='https://proxy.golang.org/golang.org/x/crypto/@v/v0.0.0-20180904163835-0709b304e793.mod',
    ),
    origin(
      name='go-mod-136.mod',
      sha256='5d01144d948412591d8f11d49f7a74fadace58e12d7366cf0af992147e52486d',
      url='https://proxy.golang.org/golang.org/x/crypto/@v/v0.0.0-20181203042331-505ab145d0a9.mod',
    ),
    origin(
      name='go-mod-137.mod',
      sha256='33ed070a5a66e0960685ac5386440e1b59899e74d8a38a1180685e72a2195ded',
      url='https://proxy.golang.org/golang.org/x/crypto/@v/v0.0.0-20190308221718-c2843e01d9a2.mod',
    ),
    origin(
      name='go-mod-138.mod',
      sha256='3ab9f01f4610fe7b39bd85d68e8d97825351e7e282c39cda41457c2a276f3be3',
      url='https://proxy.golang.org/golang.org/x/crypto/@v/v0.0.0-20190621222207-cc06ce4a13d4.mod',
    ),
    origin(
      name='go-mod-139.zip',
      sha256='c9243b83bd4573a31f2895a298658204529b55fa5daa6a73dc7cc39b247d8f1d',
      url='https://proxy.golang.org/golang.org/x/crypto/@v/v0.0.0-20190621222207-cc06ce4a13d4.zip',
    ),
    origin(
      name='go-mod-140.mod',
      sha256='3ab9f01f4610fe7b39bd85d68e8d97825351e7e282c39cda41457c2a276f3be3',
      url='https://proxy.golang.org/golang.org/x/crypto/@v/v0.0.0-20191011191535-87dc89f01550.mod',
    ),
    origin(
      name='go-mod-141.mod',
      sha256='b2b12d09f81915fbcf4226009e50f9efda8bd3757d2055d8ec07977e65bc6618',
      url='https://proxy.golang.org/golang.org/x/crypto/@v/v0.0.0-20191122220453-ac88ee75c92c.mod',
    ),
    origin(
      name='go-mod-142.zip',
      sha256='eb3a07dd0f2635696680107f17c7634f93e749cc23c421673a8fdf960d77e806',
      url='https://proxy.golang.org/golang.org/x/crypto/@v/v0.0.0-20191122220453-ac88ee75c92c.zip',
    ),
    origin(
      name='go-mod-143.mod',
      sha256='169b05225c8e2729727e0679ae3911918dfe1c4b18bed5ee0fae29f9ed77b207',
      url='https://proxy.golang.org/golang.org/x/lint/@v/v0.0.0-20181026193005-c67002cb31c3.mod',
    ),
    origin(
      name='go-mod-144.mod',
      sha256='79df4350b922a8d193782e5600f88280a2b9d41781bfb3760c09bf52ad3023bf',
      url='https://proxy.golang.org/golang.org/x/lint/@v/v0.0.0-20190313153728-d0100b6bd8b3.mod',
    ),
    origin(
      name='go-mod-145.mod',
      sha256='b288f088fd851885a6d348339e2f588e58a94e6c76e5e634ae1d67c2749eb413',
      url='https://proxy.golang.org/golang.org/x/mod/@v/v0.2.0.mod',
    ),
    origin(
      name='go-mod-146.mod',
      sha256='3e08f487ddda1851b891df5b1d04bb1a01b84d6d702aa82d9efbccde0aa7df81',
      url='https://proxy.golang.org/golang.org/x/net/@v/v0.0.0-20180826012351-8a410e7b638d.mod',
    ),
    origin(
      name='go-mod-147.mod',
      sha256='3e08f487ddda1851b891df5b1d04bb1a01b84d6d702aa82d9efbccde0aa7df81',
      url='https://proxy.golang.org/golang.org/x/net/@v/v0.0.0-20181114220301-adae6a3d119a.mod',
    ),
    origin(
      name='go-mod-148.mod',
      sha256='3e08f487ddda1851b891df5b1d04bb1a01b84d6d702aa82d9efbccde0aa7df81',
      url='https://proxy.golang.org/golang.org/x/net/@v/v0.0.0-20181220203305-927f97764cc3.mod',
    ),
    origin(
      name='go-mod-149.mod',
      sha256='f7046769daac02beb57cbcc481280df59fb403c96fe8262282aba858c7f7fa4d',
      url='https://proxy.golang.org/golang.org/x/net/@v/v0.0.0-20190311183353-d8887717615a.mod',
    ),
    origin(
      name='go-mod-150.mod',
      sha256='f7046769daac02beb57cbcc481280df59fb403c96fe8262282aba858c7f7fa4d',
      url='https://proxy.golang.org/golang.org/x/net/@v/v0.0.0-20190404232315-eb5bcb51f2a3.mod',
    ),
    origin(
      name='go-mod-151.mod',
      sha256='6ebeb3fafb09612d3ef1ff0413dfaac05bbaf8f229abde0ae0e012298dfe6702',
      url='https://proxy.golang.org/golang.org/x/net/@v/v0.0.0-20190522155817-f3200d17e092.mod',
    ),
    origin(
      name='go-mod-152.mod',
      sha256='e6efdaf78a29503f080cf6d2615e289cfb1d9e3ab7d570f53668eca2b4ab41da',
      url='https://proxy.golang.org/golang.org/x/net/@v/v0.0.0-20190620200207-3b0461eec859.mod',
    ),
    origin(
      name='go-mod-153.mod',
      sha256='e6efdaf78a29503f080cf6d2615e289cfb1d9e3ab7d570f53668eca2b4ab41da',
      url='https://proxy.golang.org/golang.org/x/net/@v/v0.0.0-20200226121028-0de0cce0169b.mod',
    ),
    origin(
      name='go-mod-154.mod',
      sha256='cbbb618da87d4f943b54bfd4f4d3a2fff3610298f04fbeeb3db388cb075f351a',
      url='https://proxy.golang.org/golang.org/x/oauth2/@v/v0.0.0-20180821212333-d2e6202438be.mod',
    ),
    origin(
      name='go-mod-155.mod',
      sha256='421f6139686d5891f3dc5a563d0995780d3279f65cad4d225cea52686794161c',
      url='https://proxy.golang.org/golang.org/x/sync/@v/v0.0.0-20180314180146-1d60e4601c6f.mod',
    ),
    origin(
      name='go-mod-156.mod',
      sha256='421f6139686d5891f3dc5a563d0995780d3279f65cad4d225cea52686794161c',
      url='https://proxy.golang.org/golang.org/x/sync/@v/v0.0.0-20181108010431-42b317875d0f.mod',
    ),
    origin(
      name='go-mod-157.mod',
      sha256='421f6139686d5891f3dc5a563d0995780d3279f65cad4d225cea52686794161c',
      url='https://proxy.golang.org/golang.org/x/sync/@v/v0.0.0-20181221193216-37e7f081c4d4.mod',
    ),
    origin(
      name='go-mod-158.mod',
      sha256='421f6139686d5891f3dc5a563d0995780d3279f65cad4d225cea52686794161c',
      url='https://proxy.golang.org/golang.org/x/sync/@v/v0.0.0-20190423024810-112230192c58.mod',
    ),
    origin(
      name='go-mod-159.zip',
      sha256='dc105c2b4d6c7ab48e54946ce2f624e8d1f5d47270eff1e88fed06cc65f91fb4',
      url='https://proxy.golang.org/golang.org/x/sync/@v/v0.0.0-20190423024810-112230192c58.zip',
    ),
    origin(
      name='go-mod-160.mod',
      sha256='421f6139686d5891f3dc5a563d0995780d3279f65cad4d225cea52686794161c',
      url='https://proxy.golang.org/golang.org/x/sync/@v/v0.0.0-20190911185100-cd5d95a43a6e.mod',
    ),
    origin(
      name='go-mod-161.zip',
      sha256='9c63fe51b0c533b258d3acc30d9319fe78679ce1a051109c9dea3105b93e2eef',
      url='https://proxy.golang.org/golang.org/x/sync/@v/v0.0.0-20190911185100-cd5d95a43a6e.zip',
    ),
    origin(
      name='go-mod-162.mod',
      sha256='8969115e4a39108848324e79a1bd8a8445230e6e3aaccbe9f8057fb50fffc8c1',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.0.0-20180830151530-49385e6e1522.mod',
    ),
    origin(
      name='go-mod-163.mod',
      sha256='8969115e4a39108848324e79a1bd8a8445230e6e3aaccbe9f8057fb50fffc8c1',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.0.0-20180905080454-ebe1bf3edb33.mod',
    ),
    origin(
      name='go-mod-164.mod',
      sha256='8969115e4a39108848324e79a1bd8a8445230e6e3aaccbe9f8057fb50fffc8c1',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.0.0-20181107165924-66b7b1311ac8.mod',
    ),
    origin(
      name='go-mod-165.mod',
      sha256='8969115e4a39108848324e79a1bd8a8445230e6e3aaccbe9f8057fb50fffc8c1',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.0.0-20181116152217-5ac8a444bdc5.mod',
    ),
    origin(
      name='go-mod-166.mod',
      sha256='8969115e4a39108848324e79a1bd8a8445230e6e3aaccbe9f8057fb50fffc8c1',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.0.0-20181205085412-a5c9d58dba9a.mod',
    ),
    origin(
      name='go-mod-167.mod',
      sha256='8969115e4a39108848324e79a1bd8a8445230e6e3aaccbe9f8057fb50fffc8c1',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.0.0-20190215142949-d0b11bdaac8a.mod',
    ),
    origin(
      name='go-mod-168.mod',
      sha256='181979e8bd57d2d9e064182da86c9a6111aa69755e888f08431ece4742aec343',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.0.0-20190412213103-97732733099d.mod',
    ),
    origin(
      name='go-mod-169.mod',
      sha256='181979e8bd57d2d9e064182da86c9a6111aa69755e888f08431ece4742aec343',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.0.0-20190422165155-953cdadca894.mod',
    ),
    origin(
      name='go-mod-170.zip',
      sha256='9bd13afb8fa4ab2d0a45fe47d5ab9d630dfcdeee066f06a97a956761af7b1cda',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.0.0-20190422165155-953cdadca894.zip',
    ),
    origin(
      name='go-mod-171.mod',
      sha256='181979e8bd57d2d9e064182da86c9a6111aa69755e888f08431ece4742aec343',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.0.0-20190515120540-06a5c4944438.mod',
    ),
    origin(
      name='go-mod-172.zip',
      sha256='cf820114a17ad28f550c8a715916fe326cde780137672dcc06178b61592eed6a',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.0.0-20190515120540-06a5c4944438.zip',
    ),
    origin(
      name='go-mod-173.mod',
      sha256='36879d586fd8001e84da8787190a11e4f78749e2a81dfe8b9b6931899fff31cf',
      url='https://proxy.golang.org/golang.org/x/text/@v/v0.3.0.mod',
    ),
    origin(
      name='go-mod-174.mod',
      sha256='38e2bcf9a8f563a15c2fba57e4c22a5963a38a95766521ad2b6f3c9cf8718fcc',
      url='https://proxy.golang.org/golang.org/x/time/@v/v0.0.0-20190308202827-9d24e82272b4.mod',
    ),
    origin(
      name='go-mod-175.mod',
      sha256='a0e02f0678fe62dc3c4b4bc77fa912c9b70de10fa9f7cf2f7aad0337392b52af',
      url='https://proxy.golang.org/golang.org/x/tools/@v/v0.0.0-20180221164845-07fd8470d635.mod',
    ),
    origin(
      name='go-mod-176.mod',
      sha256='a0e02f0678fe62dc3c4b4bc77fa912c9b70de10fa9f7cf2f7aad0337392b52af',
      url='https://proxy.golang.org/golang.org/x/tools/@v/v0.0.0-20190114222345-bf090417da8b.mod',
    ),
    origin(
      name='go-mod-177.mod',
      sha256='029638674bdf4fce7437ebc25cda0c8172674ec534b1d2edeb0b474c7d618f00',
      url='https://proxy.golang.org/golang.org/x/tools/@v/v0.0.0-20190311212946-11955173bddd.mod',
    ),
    origin(
      name='go-mod-178.mod',
      sha256='7eeccd01252b0a8983093e5b905aac5a041528477e1348f54b8aa35b6bb3406f',
      url='https://proxy.golang.org/golang.org/x/tools/@v/v0.0.0-20190628153133-6cdbf07be9d0.mod',
    ),
    origin(
      name='go-mod-179.mod',
      sha256='88d479265f886f5e598d76c003d0f257b42dbf1b895d820a12b5ab0b3501aca1',
      url='https://proxy.golang.org/golang.org/x/tools/@v/v0.0.0-20191119224855-298f0cb1881e.mod',
    ),
    origin(
      name='go-mod-180.mod',
      sha256='540dfea95768d65357004a9cbbbfc6213766ef03c8b148cd878a24fe748cacd3',
      url='https://proxy.golang.org/golang.org/x/tools/@v/v0.0.0-20200308013534-11ec41452d41.mod',
    ),
    origin(
      name='go-mod-181.zip',
      sha256='68bf9b249f3db1c12128a3c5673ba6eb28d2f2180307e0329c9c5f4421507f45',
      url='https://proxy.golang.org/golang.org/x/tools/@v/v0.0.0-20200308013534-11ec41452d41.zip',
    ),
    origin(
      name='go-mod-182.mod',
      sha256='aa5e3ec9bb7b9f681609efac019d9de1a7ba7719248ff1eaa27e78882db3d7f5',
      url='https://proxy.golang.org/golang.org/x/xerrors/@v/v0.0.0-20190717185122-a985d3407aa7.mod',
    ),
    origin(
      name='go-mod-183.mod',
      sha256='aa5e3ec9bb7b9f681609efac019d9de1a7ba7719248ff1eaa27e78882db3d7f5',
      url='https://proxy.golang.org/golang.org/x/xerrors/@v/v0.0.0-20191011141410-1b5146add898.mod',
    ),
    origin(
      name='go-mod-184.mod',
      sha256='aa5e3ec9bb7b9f681609efac019d9de1a7ba7719248ff1eaa27e78882db3d7f5',
      url='https://proxy.golang.org/golang.org/x/xerrors/@v/v0.0.0-20191204190536-9bdfabe68543.mod',
    ),
    origin(
      name='go-mod-185.mod',
      sha256='d0fb3f328a95259ddeeb7ef934f2abae0327c6a052ff1ab05a2b882178a953b8',
      url='https://proxy.golang.org/google.golang.org/appengine/@v/v1.1.0.mod',
    ),
    origin(
      name='go-mod-186.mod',
      sha256='4379a64312660353b2dadb20fd55d9968674bbc2bbcf09d50c0aba80111a64b2',
      url='https://proxy.golang.org/google.golang.org/genproto/@v/v0.0.0-20180817151627-c66870c02cf8.mod',
    ),
    origin(
      name='go-mod-187.mod',
      sha256='71de2597fd082e882ef08965ba0c3ee19d38f2df25920733cd434cf80a27ac35',
      url='https://proxy.golang.org/google.golang.org/grpc/@v/v1.19.0.mod',
    ),
    origin(
      name='go-mod-188.mod',
      sha256='565328b92f572d2c91063ffbd2f0d80630779b69b0a1da2a934319459797e3fe',
      url='https://proxy.golang.org/google.golang.org/grpc/@v/v1.21.0.mod',
    ),
    origin(
      name='go-mod-189.mod',
      sha256='6f22dc94266475313a2c8a75850cea41345aa5e338119302fca5768b4198b3ec',
      url='https://proxy.golang.org/gopkg.in/alecthomas/kingpin.v2/@v/v2.2.6.mod',
    ),
    origin(
      name='go-mod-190.mod',
      sha256='5c306e0d633cd66a11b40e2e5fbbc6da42110db7d72ea3c1524ceb45ee40c33f',
      url='https://proxy.golang.org/gopkg.in/check.v1/@v/v0.0.0-20161208181325-20d25e280405.mod',
    ),
    origin(
      name='go-mod-191.mod',
      sha256='5c306e0d633cd66a11b40e2e5fbbc6da42110db7d72ea3c1524ceb45ee40c33f',
      url='https://proxy.golang.org/gopkg.in/check.v1/@v/v1.0.0-20180628173108-788fd7840127.mod',
    ),
    origin(
      name='go-mod-192.mod',
      sha256='e305204248256627966ff85c7dc591cf2d0e7de2094d0f465849f1b62a102748',
      url='https://proxy.golang.org/gopkg.in/errgo.v2/@v/v2.1.0.mod',
    ),
    origin(
      name='go-mod-193.mod',
      sha256='e68d82c0bcc9aa906666304cef970e46938cf48fa59916a870b22cd4a3cf267f',
      url='https://proxy.golang.org/gopkg.in/resty.v1/@v/v1.12.0.mod',
    ),
    origin(
      name='go-mod-194.mod',
      sha256='774ae1fe48464083e78adc82dc80953d3ed15e14c63d86fc97fcf444aceb0d1f',
      url='https://proxy.golang.org/gopkg.in/yaml.v2/@v/v2.0.0-20170812160011-eb3733d160e7.mod',
    ),
    origin(
      name='go-mod-195.mod',
      sha256='88d979d2f093d2397f756bc86efa2ca03f73a60d668ceb391b3510029f3f7cfc',
      url='https://proxy.golang.org/gopkg.in/yaml.v2/@v/v2.2.1.mod',
    ),
    origin(
      name='go-mod-196.mod',
      sha256='88d979d2f093d2397f756bc86efa2ca03f73a60d668ceb391b3510029f3f7cfc',
      url='https://proxy.golang.org/gopkg.in/yaml.v2/@v/v2.2.2.mod',
    ),
    origin(
      name='go-mod-197.mod',
      sha256='b1c60837ea61335f14df64f3194c3cd92e0f628f6064806718950f0d7a1dbe9e',
      url='https://proxy.golang.org/honnef.co/go/tools/@v/v0.0.0-20190102054323-c2f93a96b099.mod',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Go module proxy for Packr',
  home_page='https://github.com/gobuffalo/packr',
  license='MIT',
)
