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
go-mod-000.mod cel.dev/expr/@v/v0.25.2.mod
go-mod-001.mod charm.land/bubbles/v2/@v/v2.1.1.mod
go-mod-002.mod charm.land/bubbletea/v2/@v/v2.0.8.mod
go-mod-003.mod charm.land/lipgloss/v2/@v/v2.0.6.mod
go-mod-004.mod cloud.google.com/go/@v/v0.123.0.mod
go-mod-005.mod cloud.google.com/go/auth/@v/v0.23.1.mod
go-mod-006.mod cloud.google.com/go/auth/oauth2adapt/@v/v0.2.8.mod
go-mod-007.mod cloud.google.com/go/compute/metadata/@v/v0.9.0.mod
go-mod-008.mod cloud.google.com/go/iam/@v/v1.13.0.mod
go-mod-009.mod cloud.google.com/go/monitoring/@v/v1.30.0.mod
go-mod-010.mod cloud.google.com/go/storage/@v/v1.64.0.mod
go-mod-011.mod dario.cat/mergo/@v/v1.0.0.mod
go-mod-012.zip dario.cat/mergo/@v/v1.0.0.zip
go-mod-013.mod fortio.org/safecast/@v/v1.2.0.mod
go-mod-014.zip fortio.org/safecast/@v/v1.2.0.zip
go-mod-015.mod github.com/!google!cloud!platform/opentelemetry-operations-go/detectors/gcp/@v/v1.35.0.mod
go-mod-016.mod github.com/!google!cloud!platform/opentelemetry-operations-go/exporter/metric/@v/v0.59.0.mod
go-mod-017.mod github.com/!google!cloud!platform/opentelemetry-operations-go/internal/resourcemapping/@v/v0.59.0.mod
go-mod-018.mod github.com/!ladicle/tabwriter/@v/v1.0.0.mod
go-mod-019.mod github.com/!masterminds/semver/v3/@v/v3.5.0.mod
go-mod-020.mod github.com/!microsoft/go-winio/@v/v0.6.2.mod
go-mod-021.mod github.com/!proton!mail/go-crypto/@v/v1.5.2.mod
go-mod-022.zip github.com/!proton!mail/go-crypto/@v/v1.5.2.zip
go-mod-023.mod github.com/alecthomas/chroma/v2/@v/v2.27.0.mod
go-mod-024.mod github.com/arduino/go-paths-helper/@v/v1.14.0.mod
go-mod-025.zip github.com/arduino/go-paths-helper/@v/v1.14.0.zip
go-mod-026.mod github.com/arduino/go-properties-orderedmap/@v/v1.9.1.mod
go-mod-027.zip github.com/arduino/go-properties-orderedmap/@v/v1.9.1.zip
go-mod-028.mod github.com/arduino/go-serial-utils/@v/v0.1.4.mod
go-mod-029.zip github.com/arduino/go-serial-utils/@v/v0.1.4.zip
go-mod-030.mod github.com/arduino/go-timeutils/@v/v1.0.0.mod
go-mod-031.zip github.com/arduino/go-timeutils/@v/v1.0.0.zip
go-mod-032.mod github.com/arduino/go-win32-utils/@v/v1.0.1.mod
go-mod-033.zip github.com/arduino/go-win32-utils/@v/v1.0.1.zip
go-mod-034.mod github.com/arduino/pluggable-discovery-protocol-handler/v2/@v/v2.2.4.mod
go-mod-035.zip github.com/arduino/pluggable-discovery-protocol-handler/v2/@v/v2.2.4.zip
go-mod-036.mod github.com/arduino/pluggable-monitor-protocol-handler/@v/v0.9.4.mod
go-mod-037.mod github.com/atotto/clipboard/@v/v0.1.4.mod
go-mod-038.mod github.com/aws/aws-sdk-go-v2/@v/v1.43.4.mod
go-mod-039.mod github.com/aws/aws-sdk-go-v2/aws/protocol/eventstream/@v/v1.7.16.mod
go-mod-040.mod github.com/aws/aws-sdk-go-v2/config/@v/v1.32.35.mod
go-mod-041.mod github.com/aws/aws-sdk-go-v2/credentials/@v/v1.19.34.mod
go-mod-042.mod github.com/aws/aws-sdk-go-v2/feature/ec2/imds/@v/v1.18.35.mod
go-mod-043.mod github.com/aws/aws-sdk-go-v2/internal/configsources/@v/v1.4.35.mod
go-mod-044.mod github.com/aws/aws-sdk-go-v2/internal/endpoints/v2/@v/v2.7.35.mod
go-mod-045.mod github.com/aws/aws-sdk-go-v2/internal/v4a/@v/v1.4.36.mod
go-mod-046.mod github.com/aws/aws-sdk-go-v2/service/internal/accept-encoding/@v/v1.13.15.mod
go-mod-047.mod github.com/aws/aws-sdk-go-v2/service/internal/checksum/@v/v1.9.28.mod
go-mod-048.mod github.com/aws/aws-sdk-go-v2/service/internal/presigned-url/@v/v1.13.35.mod
go-mod-049.mod github.com/aws/aws-sdk-go-v2/service/internal/s3shared/@v/v1.19.36.mod
go-mod-050.mod github.com/aws/aws-sdk-go-v2/service/s3/@v/v1.106.5.mod
go-mod-051.mod github.com/aws/aws-sdk-go-v2/service/signin/@v/v1.5.4.mod
go-mod-052.mod github.com/aws/aws-sdk-go-v2/service/sso/@v/v1.33.4.mod
go-mod-053.mod github.com/aws/aws-sdk-go-v2/service/ssooidc/@v/v1.38.4.mod
go-mod-054.mod github.com/aws/aws-sdk-go-v2/service/sts/@v/v1.45.4.mod
go-mod-055.mod github.com/aws/smithy-go/@v/v1.27.6.mod
go-mod-056.mod github.com/bgentry/go-netrc/@v/v0.0.0-20140422174119-9fd32a8b3d3d.mod
go-mod-057.mod github.com/cespare/xxhash/v2/@v/v2.3.0.mod
go-mod-058.mod github.com/chainguard-dev/git-urls/@v/v1.0.2.mod
go-mod-059.mod github.com/charmbracelet/colorprofile/@v/v0.4.3.mod
go-mod-060.mod github.com/charmbracelet/ultraviolet/@v/v0.0.0-20260811164956-006e29f97886.mod
go-mod-061.mod github.com/charmbracelet/x/ansi/@v/v0.11.8.mod
go-mod-062.mod github.com/charmbracelet/x/term/@v/v0.2.2.mod
go-mod-063.mod github.com/charmbracelet/x/termios/@v/v0.1.1.mod
go-mod-064.mod github.com/charmbracelet/x/windows/@v/v0.2.2.mod
go-mod-065.mod github.com/clipperhouse/displaywidth/@v/v0.11.0.mod
go-mod-066.mod github.com/clipperhouse/uax29/v2/@v/v2.7.0.mod
go-mod-067.zip github.com/clipperhouse/uax29/v2/@v/v2.7.0.zip
go-mod-068.mod github.com/cloudflare/circl/@v/v1.6.3.mod
go-mod-069.zip github.com/cloudflare/circl/@v/v1.6.3.zip
go-mod-070.mod github.com/cmaglie/easyjson/@v/v0.8.1.mod
go-mod-071.zip github.com/cmaglie/easyjson/@v/v0.8.1.zip
go-mod-072.mod github.com/cmaglie/pb/@v/v1.0.27.mod
go-mod-073.zip github.com/cmaglie/pb/@v/v1.0.27.zip
go-mod-074.mod github.com/cncf/xds/go/@v/v0.0.0-20260202195803-dba9d589def2.mod
go-mod-075.mod github.com/codeclysm/extract/v4/@v/v4.0.2.mod
go-mod-076.zip github.com/codeclysm/extract/v4/@v/v4.0.2.zip
go-mod-077.mod github.com/cpuguy83/go-md2man/v2/@v/v2.0.6.mod
go-mod-078.zip github.com/cpuguy83/go-md2man/v2/@v/v2.0.6.zip
go-mod-079.mod github.com/creack/goselect/@v/v0.1.2.mod
go-mod-080.zip github.com/creack/goselect/@v/v0.1.2.zip
go-mod-081.mod github.com/cyphar/filepath-securejoin/@v/v0.6.1.mod
go-mod-082.zip github.com/cyphar/filepath-securejoin/@v/v0.6.1.zip
go-mod-083.mod github.com/davecgh/go-spew/@v/v1.1.2-0.20180830191138-d8f796af33cc.mod
go-mod-084.mod github.com/djherbis/buffer/@v/v1.2.0.mod
go-mod-085.zip github.com/djherbis/buffer/@v/v1.2.0.zip
go-mod-086.mod github.com/djherbis/nio/v3/@v/v3.0.1.mod
go-mod-087.zip github.com/djherbis/nio/v3/@v/v3.0.1.zip
go-mod-088.mod github.com/dlclark/regexp2/v2/@v/v2.7.1.mod
go-mod-089.mod github.com/dominikbraun/graph/@v/v0.23.0.mod
go-mod-090.mod github.com/dustin/go-humanize/@v/v1.0.1.mod
go-mod-091.mod github.com/elliotchance/orderedmap/v3/@v/v3.1.1.mod
go-mod-092.mod github.com/emirpasic/gods/@v/v1.18.1.mod
go-mod-093.zip github.com/emirpasic/gods/@v/v1.18.1.zip
go-mod-094.mod github.com/envoyproxy/go-control-plane/envoy/@v/v1.39.0.mod
go-mod-095.mod github.com/envoyproxy/protoc-gen-validate/@v/v1.3.3.mod
go-mod-096.mod github.com/fatih/color/@v/v1.19.0.mod
go-mod-097.zip github.com/fatih/color/@v/v1.19.0.zip
go-mod-098.mod github.com/felixge/httpsnoop/@v/v1.1.0.mod
go-mod-099.mod github.com/fsnotify/fsnotify/@v/v1.10.1.mod
go-mod-100.zip github.com/fsnotify/fsnotify/@v/v1.10.1.zip
go-mod-101.mod github.com/go-git/gcfg/@v/v1.5.1-0.20230307220236-3a3c6141e376.mod
go-mod-102.zip github.com/go-git/gcfg/@v/v1.5.1-0.20230307220236-3a3c6141e376.zip
go-mod-103.mod github.com/go-git/go-billy/v5/@v/v5.9.2.mod
go-mod-104.zip github.com/go-git/go-billy/v5/@v/v5.9.2.zip
go-mod-105.mod github.com/go-git/go-git/v5/@v/v5.19.3.mod
go-mod-106.zip github.com/go-git/go-git/v5/@v/v5.19.3.zip
go-mod-107.mod github.com/go-jose/go-jose/v4/@v/v4.1.4.mod
go-mod-108.mod github.com/go-logr/logr/@v/v1.4.4.mod
go-mod-109.mod github.com/go-logr/stdr/@v/v1.2.2.mod
go-mod-110.mod github.com/go-task/slim-sprig/v3/@v/v3.0.0.mod
go-mod-111.mod github.com/go-task/task/v3/@v/v3.53.1.mod
go-mod-112.mod github.com/go-task/template/@v/v0.2.0.mod
go-mod-113.mod github.com/go-viper/mapstructure/v2/@v/v2.4.0.mod
go-mod-114.zip github.com/go-viper/mapstructure/v2/@v/v2.4.0.zip
go-mod-115.mod github.com/goccy/go-json/@v/v0.11.2.mod
go-mod-116.zip github.com/goccy/go-json/@v/v0.11.2.zip
go-mod-117.mod github.com/gofrs/uuid/v5/@v/v5.5.1.mod
go-mod-118.zip github.com/gofrs/uuid/v5/@v/v5.5.1.zip
go-mod-119.mod github.com/golang/groupcache/@v/v0.0.0-20241129210726-2c02b8208cf8.mod
go-mod-120.zip github.com/golang/groupcache/@v/v0.0.0-20241129210726-2c02b8208cf8.zip
go-mod-121.mod github.com/google/s2a-go/@v/v0.1.9.mod
go-mod-122.mod github.com/google/uuid/@v/v1.6.0.mod
go-mod-123.mod github.com/googleapis/enterprise-certificate-proxy/@v/v0.3.20.mod
go-mod-124.mod github.com/googleapis/gax-go/v2/@v/v2.23.0.mod
go-mod-125.mod github.com/h2non/filetype/@v/v1.1.3.mod
go-mod-126.zip github.com/h2non/filetype/@v/v1.1.3.zip
go-mod-127.mod github.com/hashicorp/aws-sdk-go-base/v2/@v/v2.0.0-beta.74.mod
go-mod-128.mod github.com/hashicorp/errwrap/@v/v1.1.0.mod
go-mod-129.mod github.com/hashicorp/go-cleanhttp/@v/v0.5.2.mod
go-mod-130.mod github.com/hashicorp/go-getter/@v/v1.8.8.mod
go-mod-131.mod github.com/hashicorp/go-multierror/@v/v1.1.1.mod
go-mod-132.mod github.com/hashicorp/go-version/@v/v1.9.0.mod
go-mod-133.mod github.com/inconshreveable/mousetrap/@v/v1.1.0.mod
go-mod-134.mod github.com/itchyny/gojq/@v/v0.12.8.mod
go-mod-135.mod github.com/itchyny/timefmt-go/@v/v0.1.3.mod
go-mod-136.mod github.com/jbenet/go-context/@v/v0.0.0-20150711004518-d14ea06fba99.mod
go-mod-137.zip github.com/jbenet/go-context/@v/v0.0.0-20150711004518-d14ea06fba99.zip
go-mod-138.mod github.com/joho/godotenv/@v/v1.5.1.mod
go-mod-139.mod github.com/josharian/intern/@v/v1.0.0.mod
go-mod-140.zip github.com/josharian/intern/@v/v1.0.0.zip
go-mod-141.mod github.com/juju/errors/@v/v1.0.0.mod
go-mod-142.zip github.com/juju/errors/@v/v1.0.0.zip
go-mod-143.mod github.com/kevinburke/ssh_config/@v/v1.2.0.mod
go-mod-144.zip github.com/kevinburke/ssh_config/@v/v1.2.0.zip
go-mod-145.mod github.com/klauspost/compress/@v/v1.20.3.mod
go-mod-146.zip github.com/klauspost/compress/@v/v1.20.3.zip
go-mod-147.mod github.com/klauspost/cpuid/v2/@v/v2.4.0.mod
go-mod-148.mod github.com/klauspost/pgzip/@v/v1.2.6.mod
go-mod-149.mod github.com/leonelquinteros/gotext/@v/v1.7.2.mod
go-mod-150.zip github.com/leonelquinteros/gotext/@v/v1.7.2.zip
go-mod-151.mod github.com/lucasb-eyer/go-colorful/@v/v1.4.1.mod
go-mod-152.mod github.com/marcinbor85/gohex/@v/v0.1.0.mod
go-mod-153.zip github.com/marcinbor85/gohex/@v/v0.1.0.zip
go-mod-154.mod github.com/mattn/go-colorable/@v/v0.1.16.mod
go-mod-155.zip github.com/mattn/go-colorable/@v/v0.1.16.zip
go-mod-156.mod github.com/mattn/go-isatty/@v/v0.0.24.mod
go-mod-157.zip github.com/mattn/go-isatty/@v/v0.0.24.zip
go-mod-158.mod github.com/mattn/go-runewidth/@v/v0.0.27.mod
go-mod-159.zip github.com/mattn/go-runewidth/@v/v0.0.27.zip
go-mod-160.mod github.com/mitchellh/go-homedir/@v/v1.1.0.mod
go-mod-161.mod github.com/mitchellh/hashstructure/v2/@v/v2.0.2.mod
go-mod-162.mod github.com/muesli/cancelreader/@v/v0.2.2.mod
go-mod-163.mod github.com/pelletier/go-toml/v2/@v/v2.4.3.mod
go-mod-164.zip github.com/pelletier/go-toml/v2/@v/v2.4.3.zip
go-mod-165.mod github.com/pierrec/lz4/v4/@v/v4.1.27.mod
go-mod-166.mod github.com/pjbgf/sha1cd/@v/v0.7.0.mod
go-mod-167.zip github.com/pjbgf/sha1cd/@v/v0.7.0.zip
go-mod-168.mod github.com/planetscale/vtprotobuf/@v/v0.6.1-0.20250313105119-ba97887b0a25.mod
go-mod-169.mod github.com/puzpuzpuz/xsync/v4/@v/v4.5.0.mod
go-mod-170.mod github.com/rifflock/lfshook/@v/v0.0.0-20180920164130-b9218ef580f5.mod
go-mod-171.zip github.com/rifflock/lfshook/@v/v0.0.0-20180920164130-b9218ef580f5.zip
go-mod-172.mod github.com/rivo/uniseg/@v/v0.4.7.mod
go-mod-173.mod github.com/rogpeppe/go-internal/@v/v1.16.0.mod
go-mod-174.mod github.com/russross/blackfriday/v2/@v/v2.1.0.mod
go-mod-175.zip github.com/russross/blackfriday/v2/@v/v2.1.0.zip
go-mod-176.mod github.com/sagikazarmark/locafero/@v/v0.11.0.mod
go-mod-177.zip github.com/sagikazarmark/locafero/@v/v0.11.0.zip
go-mod-178.mod github.com/sajari/fuzzy/@v/v1.0.0.mod
go-mod-179.mod github.com/schollz/closestmatch/@v/v2.1.0+incompatible.mod
go-mod-180.zip github.com/schollz/closestmatch/@v/v2.1.0+incompatible.zip
go-mod-181.mod github.com/sergi/go-diff/@v/v1.4.0.mod
go-mod-182.zip github.com/sergi/go-diff/@v/v1.4.0.zip
go-mod-183.mod github.com/sirupsen/logrus/@v/v1.10.2.mod
go-mod-184.zip github.com/sirupsen/logrus/@v/v1.10.2.zip
go-mod-185.mod github.com/skeema/knownhosts/@v/v1.3.1.mod
go-mod-186.zip github.com/skeema/knownhosts/@v/v1.3.1.zip
go-mod-187.mod github.com/sourcegraph/conc/@v/v0.3.1-0.20240121214520-5f936abd7ae8.mod
go-mod-188.zip github.com/sourcegraph/conc/@v/v0.3.1-0.20240121214520-5f936abd7ae8.zip
go-mod-189.mod github.com/spf13/afero/@v/v1.15.0.mod
go-mod-190.zip github.com/spf13/afero/@v/v1.15.0.zip
go-mod-191.mod github.com/spf13/cast/@v/v1.10.0.mod
go-mod-192.zip github.com/spf13/cast/@v/v1.10.0.zip
go-mod-193.mod github.com/spf13/cobra/@v/v1.10.2.mod
go-mod-194.zip github.com/spf13/cobra/@v/v1.10.2.zip
go-mod-195.mod github.com/spf13/pflag/@v/v1.0.10.mod
go-mod-196.zip github.com/spf13/pflag/@v/v1.0.10.zip
go-mod-197.mod github.com/spf13/viper/@v/v1.21.0.mod
go-mod-198.zip github.com/spf13/viper/@v/v1.21.0.zip
go-mod-199.mod github.com/spiffe/go-spiffe/v2/@v/v2.8.1.mod
go-mod-200.mod github.com/stretchr/objx/@v/v0.5.3.mod
go-mod-201.mod github.com/stretchr/testify/@v/v1.12.1.mod
go-mod-202.mod github.com/subosito/gotenv/@v/v1.6.0.mod
go-mod-203.zip github.com/subosito/gotenv/@v/v1.6.0.zip
go-mod-204.mod github.com/u-root/u-root/@v/v0.16.0.mod
go-mod-205.mod github.com/u-root/uio/@v/v0.0.0-20240224005618-d2acac8f3701.mod
go-mod-206.mod github.com/ulikunitz/xz/@v/v0.5.17.mod
go-mod-207.zip github.com/ulikunitz/xz/@v/v0.5.17.zip
go-mod-208.mod github.com/xanzy/ssh-agent/@v/v0.3.3.mod
go-mod-209.zip github.com/xanzy/ssh-agent/@v/v0.3.3.zip
go-mod-210.mod github.com/xeipuuv/gojsonpointer/@v/v0.0.0-20180127040702-4e3ac2762d5f.mod
go-mod-211.mod github.com/xeipuuv/gojsonreference/@v/v0.0.0-20180127040603-bd5ef7bd5415.mod
go-mod-212.mod github.com/xeipuuv/gojsonschema/@v/v1.2.0.mod
go-mod-213.mod github.com/xo/terminfo/@v/v0.0.0-20220910002029-abceb7e1c41e.mod
go-mod-214.mod github.com/zeebo/xxh3/@v/v1.1.0.mod
go-mod-215.mod go.bug.st/downloader/v3/@v/v3.0.1.mod
go-mod-216.zip go.bug.st/downloader/v3/@v/v3.0.1.zip
go-mod-217.mod go.bug.st/f/@v/v0.5.0.mod
go-mod-218.zip go.bug.st/f/@v/v0.5.0.zip
go-mod-219.mod go.bug.st/relaxed-semver/@v/v0.15.0.mod
go-mod-220.zip go.bug.st/relaxed-semver/@v/v0.15.0.zip
go-mod-221.mod go.bug.st/serial/@v/v1.6.4.mod
go-mod-222.zip go.bug.st/serial/@v/v1.6.4.zip
go-mod-223.mod go.bug.st/testifyjson/@v/v1.3.0.mod
go-mod-224.mod go.opentelemetry.io/auto/sdk/@v/v1.2.1.mod
go-mod-225.mod go.opentelemetry.io/contrib/detectors/gcp/@v/v1.45.0.mod
go-mod-226.mod go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/@v/v0.70.0.mod
go-mod-227.mod go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/@v/v0.70.0.mod
go-mod-228.mod go.opentelemetry.io/otel/@v/v1.47.0.mod
go-mod-229.mod go.opentelemetry.io/otel/log/@v/v1.47.0.mod
go-mod-230.mod go.opentelemetry.io/otel/metric/@v/v1.47.0.mod
go-mod-231.mod go.opentelemetry.io/otel/sdk/@v/v1.47.0.mod
go-mod-232.mod go.opentelemetry.io/otel/sdk/metric/@v/v1.47.0.mod
go-mod-233.mod go.opentelemetry.io/otel/trace/@v/v1.47.0.mod
go-mod-234.mod go.yaml.in/yaml/v3/@v/v3.0.5.mod
go-mod-235.zip go.yaml.in/yaml/v3/@v/v3.0.5.zip
go-mod-236.mod golang.org/x/crypto/@v/v0.56.0.mod
go-mod-237.zip golang.org/x/crypto/@v/v0.56.0.zip
go-mod-238.mod golang.org/x/net/@v/v0.58.0.mod
go-mod-239.zip golang.org/x/net/@v/v0.58.0.zip
go-mod-240.mod golang.org/x/oauth2/@v/v0.36.0.mod
go-mod-241.mod golang.org/x/sync/@v/v0.24.0.mod
go-mod-242.mod golang.org/x/sys/@v/v0.49.0.mod
go-mod-243.zip golang.org/x/sys/@v/v0.49.0.zip
go-mod-244.mod golang.org/x/term/@v/v0.47.0.mod
go-mod-245.zip golang.org/x/term/@v/v0.47.0.zip
go-mod-246.mod golang.org/x/text/@v/v0.43.0.mod
go-mod-247.zip golang.org/x/text/@v/v0.43.0.zip
go-mod-248.mod golang.org/x/time/@v/v0.15.0.mod
go-mod-249.mod google.golang.org/api/@v/v0.293.0.mod
go-mod-250.mod google.golang.org/genproto/@v/v0.0.0-20260724162435-b2f20204f0df.mod
go-mod-251.zip google.golang.org/genproto/@v/v0.0.0-20260724162435-b2f20204f0df.zip
go-mod-252.mod google.golang.org/genproto/googleapis/api/@v/v0.0.0-20260724162435-b2f20204f0df.mod
go-mod-253.mod google.golang.org/genproto/googleapis/rpc/@v/v0.0.0-20261019180522-ce908d29299b.mod
go-mod-254.zip google.golang.org/genproto/googleapis/rpc/@v/v0.0.0-20261019180522-ce908d29299b.zip
go-mod-255.mod google.golang.org/grpc/@v/v1.84.0.mod
go-mod-256.zip google.golang.org/grpc/@v/v1.84.0.zip
go-mod-257.mod google.golang.org/protobuf/@v/v1.36.12.mod
go-mod-258.zip google.golang.org/protobuf/@v/v1.36.12.zip
go-mod-259.mod gopkg.in/warnings.v0/@v/v0.1.2.mod
go-mod-260.zip gopkg.in/warnings.v0/@v/v0.1.2.zip
go-mod-261.mod gopkg.in/yaml.v3/@v/v3.0.1.mod
go-mod-262.zip gopkg.in/yaml.v3/@v/v3.0.1.zip
go-mod-263.mod mvdan.cc/sh/moreinterp/@v/v0.0.0-20260817215856-d6550df7ed8d.mod
go-mod-264.mod mvdan.cc/sh/v3/@v/v3.13.2-0.20260817215856-d6550df7ed8d.mod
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

nix_arduino_cli_go_modules = package(
  name='arduino-cli-go-modules',
  version='1.6.0',
  sources=(
    origin(
      name='go-mod-000.mod',
      sha256='67452750d57eccae2633b174e66468b72632ede744addb4de2c0b26ddd38a8e1',
      url='https://proxy.golang.org/cel.dev/expr/@v/v0.25.2.mod',
    ),
    origin(
      name='go-mod-001.mod',
      sha256='135ab3850dde855313d5b91e21e39ccb6c5a607f184d4834c93d01b4c2e1e8ac',
      url='https://proxy.golang.org/charm.land/bubbles/v2/@v/v2.1.1.mod',
    ),
    origin(
      name='go-mod-002.mod',
      sha256='751049c026efd6817be643df2a8bfc4dd459048ead81a6db9f9748e520bfd595',
      url='https://proxy.golang.org/charm.land/bubbletea/v2/@v/v2.0.8.mod',
    ),
    origin(
      name='go-mod-003.mod',
      sha256='a53ac4e91e3cad3a953594f11035a9379573ebbf72d3d4c52a73c45ee48599dc',
      url='https://proxy.golang.org/charm.land/lipgloss/v2/@v/v2.0.6.mod',
    ),
    origin(
      name='go-mod-004.mod',
      sha256='d0db7eaf5641f2724ec47b9880cf1920de0e1dd56014ddbf794845d960c53dba',
      url='https://proxy.golang.org/cloud.google.com/go/@v/v0.123.0.mod',
    ),
    origin(
      name='go-mod-005.mod',
      sha256='45c2f3b99333b7b78340de895db41ad2bff7dd562abdace20d7314c2eb8c6c9d',
      url='https://proxy.golang.org/cloud.google.com/go/auth/@v/v0.23.1.mod',
    ),
    origin(
      name='go-mod-006.mod',
      sha256='17738c6a081204b38fee07bd815473d8d536a703ea78afa01ff63f0973c359d4',
      url='https://proxy.golang.org/cloud.google.com/go/auth/oauth2adapt/@v/v0.2.8.mod',
    ),
    origin(
      name='go-mod-007.mod',
      sha256='80aefcb99e7ffca922974c5ebae6cc480e6be8845b9f4b28e7a1d3055525df08',
      url='https://proxy.golang.org/cloud.google.com/go/compute/metadata/@v/v0.9.0.mod',
    ),
    origin(
      name='go-mod-008.mod',
      sha256='743dd5259056c55352692b776dc0cdc5125d39763abd1ba549a454a8288e8016',
      url='https://proxy.golang.org/cloud.google.com/go/iam/@v/v1.13.0.mod',
    ),
    origin(
      name='go-mod-009.mod',
      sha256='7feb16bf42f0bc321d9e9ba9f0c35f9472a9e91811af4614606ddf7e6ef9966e',
      url='https://proxy.golang.org/cloud.google.com/go/monitoring/@v/v1.30.0.mod',
    ),
    origin(
      name='go-mod-010.mod',
      sha256='081d7e5cf569c3feed2d5fd18a588e01f54d1e9e2d16cac72eba0aca02ee343c',
      url='https://proxy.golang.org/cloud.google.com/go/storage/@v/v1.64.0.mod',
    ),
    origin(
      name='go-mod-011.mod',
      sha256='e23c4b803a6c6e6e45747946e87d24704cd77756cc484bdfd17b57223bf320d6',
      url='https://proxy.golang.org/dario.cat/mergo/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-012.zip',
      sha256='1a7ef396709c5835216bb47ba9218dd440ac5307583c69d1798ce9e457f1311d',
      url='https://proxy.golang.org/dario.cat/mergo/@v/v1.0.0.zip',
    ),
    origin(
      name='go-mod-013.mod',
      sha256='63fc5b8df3e6e8113210313d06faea306ccf09b17a20ec8762ba36b45b5ea2b4',
      url='https://proxy.golang.org/fortio.org/safecast/@v/v1.2.0.mod',
    ),
    origin(
      name='go-mod-014.zip',
      sha256='ce612fd17b40e53a5e0d2cba9434fd7f00004fc6416dd009fa36250a5aea67fc',
      url='https://proxy.golang.org/fortio.org/safecast/@v/v1.2.0.zip',
    ),
    origin(
      name='go-mod-015.mod',
      sha256='7dbfb28ccec3cc4fdcd3cfc5fab2350b779a3c321b787012ef38eea87b91cd1e',
      url='https://proxy.golang.org/github.com/!google!cloud!platform/opentelemetry-operations-go/detectors/gcp/@v/v1.35.0.mod',
    ),
    origin(
      name='go-mod-016.mod',
      sha256='fa36b946a8ebe098d4505142f25e520610442b619e1a7b79fcd6d8a58c6a3545',
      url='https://proxy.golang.org/github.com/!google!cloud!platform/opentelemetry-operations-go/exporter/metric/@v/v0.59.0.mod',
    ),
    origin(
      name='go-mod-017.mod',
      sha256='8baa773017b9dd7f106b6f66363daea1a258a45400b5ac3bd4e28238b8059b54',
      url='https://proxy.golang.org/github.com/!google!cloud!platform/opentelemetry-operations-go/internal/resourcemapping/@v/v0.59.0.mod',
    ),
    origin(
      name='go-mod-018.mod',
      sha256='09a52dd90ca3f342760347b896290cf1a3f3e358574d65985ba0fb075a636fe6',
      url='https://proxy.golang.org/github.com/!ladicle/tabwriter/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-019.mod',
      sha256='7462a48cd90958d6fc79f674abb7ec89fa477a1cf4f292994ecb72a043c57d03',
      url='https://proxy.golang.org/github.com/!masterminds/semver/v3/@v/v3.5.0.mod',
    ),
    origin(
      name='go-mod-020.mod',
      sha256='47fb19990ebb31954f3aa784ff45f4c93a9e86ac3e1297d7ca87c614aeffe2cb',
      url='https://proxy.golang.org/github.com/!microsoft/go-winio/@v/v0.6.2.mod',
    ),
    origin(
      name='go-mod-021.mod',
      sha256='ed1f85c71a923884ce7d473567633be6029daa68cc80f277ff15278756943635',
      url='https://proxy.golang.org/github.com/!proton!mail/go-crypto/@v/v1.5.2.mod',
    ),
    origin(
      name='go-mod-022.zip',
      sha256='6ce5df4da97350b69637df5918fa1431816180ca1ab3a9850b3f69c14575a7e8',
      url='https://proxy.golang.org/github.com/!proton!mail/go-crypto/@v/v1.5.2.zip',
    ),
    origin(
      name='go-mod-023.mod',
      sha256='eeaef52bd74315d588d6799990ba08cc209a70e748473c3a4333349944871a10',
      url='https://proxy.golang.org/github.com/alecthomas/chroma/v2/@v/v2.27.0.mod',
    ),
    origin(
      name='go-mod-024.mod',
      sha256='b20ef966d72c86276655b0fc50079b6f2cfdcb416b0d80b4839dcf76132c3890',
      url='https://proxy.golang.org/github.com/arduino/go-paths-helper/@v/v1.14.0.mod',
    ),
    origin(
      name='go-mod-025.zip',
      sha256='f13a277a8f6216d5a40624d0a3c920d2666e2731227e63271d606f3fb6e19a00',
      url='https://proxy.golang.org/github.com/arduino/go-paths-helper/@v/v1.14.0.zip',
    ),
    origin(
      name='go-mod-026.mod',
      sha256='328d8bc187aaadd94e2af46502e63d2f0c2b68b5404d9d59ec32cd27be156dce',
      url='https://proxy.golang.org/github.com/arduino/go-properties-orderedmap/@v/v1.9.1.mod',
    ),
    origin(
      name='go-mod-027.zip',
      sha256='e5038a3370f587bc7b131df6894b771e62f6da9c980c84acb9e360b8e20faf20',
      url='https://proxy.golang.org/github.com/arduino/go-properties-orderedmap/@v/v1.9.1.zip',
    ),
    origin(
      name='go-mod-028.mod',
      sha256='e2a3d3e15cdc0a39e4e94688ad27f4b5b10d89f245d4debd4ff632e75de074ee',
      url='https://proxy.golang.org/github.com/arduino/go-serial-utils/@v/v0.1.4.mod',
    ),
    origin(
      name='go-mod-029.zip',
      sha256='bc323dcca881c49606ce966e1fc7e2ca6813b0045d01b0df6c7a8512ace549ca',
      url='https://proxy.golang.org/github.com/arduino/go-serial-utils/@v/v0.1.4.zip',
    ),
    origin(
      name='go-mod-030.mod',
      sha256='950318567a241350f1d5b82bb0f28f5d4385f3a07c30beabfdfdeba8e65c07af',
      url='https://proxy.golang.org/github.com/arduino/go-timeutils/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-031.zip',
      sha256='404446ad3ac8ce91b354a8be51a6627cf6244e0f53523c58ec50c874e99f5545',
      url='https://proxy.golang.org/github.com/arduino/go-timeutils/@v/v1.0.0.zip',
    ),
    origin(
      name='go-mod-032.mod',
      sha256='4dffd4a6fac27114145928243acaa49bb8557b159a6e844c3eaa6974bcaced50',
      url='https://proxy.golang.org/github.com/arduino/go-win32-utils/@v/v1.0.1.mod',
    ),
    origin(
      name='go-mod-033.zip',
      sha256='6612bf046500ad1f71adddee4334adced6a8d9c35f3885a477eaac91738938de',
      url='https://proxy.golang.org/github.com/arduino/go-win32-utils/@v/v1.0.1.zip',
    ),
    origin(
      name='go-mod-034.mod',
      sha256='7ebf25554d023c886c234b34d4829859770ba87441080873b509b6757f662562',
      url='https://proxy.golang.org/github.com/arduino/pluggable-discovery-protocol-handler/v2/@v/v2.2.4.mod',
    ),
    origin(
      name='go-mod-035.zip',
      sha256='57dbae5616c9f04225ca11d70f30d9f85c7b2ce01bf6a187121f5fece481adf9',
      url='https://proxy.golang.org/github.com/arduino/pluggable-discovery-protocol-handler/v2/@v/v2.2.4.zip',
    ),
    origin(
      name='go-mod-036.mod',
      sha256='348a34c5aff053701c2f158ba139158e27f1b9cdc5920db4bbb7c7c93cbbf7b9',
      url='https://proxy.golang.org/github.com/arduino/pluggable-monitor-protocol-handler/@v/v0.9.4.mod',
    ),
    origin(
      name='go-mod-037.mod',
      sha256='871822cbc7df3792f78a100886b7f499f73555938e336b918682119688ea8ad0',
      url='https://proxy.golang.org/github.com/atotto/clipboard/@v/v0.1.4.mod',
    ),
    origin(
      name='go-mod-038.mod',
      sha256='cf73358611d731d624e7ee87cc33fa09c9c11f4e8705109069dc3a0eca0e37c2',
      url='https://proxy.golang.org/github.com/aws/aws-sdk-go-v2/@v/v1.43.4.mod',
    ),
    origin(
      name='go-mod-039.mod',
      sha256='3991345e5ebf7958897297d7ae7144b0621e1606d6026183e3053708b30fa92a',
      url='https://proxy.golang.org/github.com/aws/aws-sdk-go-v2/aws/protocol/eventstream/@v/v1.7.16.mod',
    ),
    origin(
      name='go-mod-040.mod',
      sha256='2dde3655994cdc3db24071a093dbfb38d0d7f74faf6dec4f4dba916abba6ebd1',
      url='https://proxy.golang.org/github.com/aws/aws-sdk-go-v2/config/@v/v1.32.35.mod',
    ),
    origin(
      name='go-mod-041.mod',
      sha256='d88b7123b5c1e4b476a2bb2cf9bbc60e16e3563196946768a685b7ace475fabd',
      url='https://proxy.golang.org/github.com/aws/aws-sdk-go-v2/credentials/@v/v1.19.34.mod',
    ),
    origin(
      name='go-mod-042.mod',
      sha256='08a658ef85512fc5e010160d03e0c0ad77b91af1f4d6678002c8181e30a6654c',
      url='https://proxy.golang.org/github.com/aws/aws-sdk-go-v2/feature/ec2/imds/@v/v1.18.35.mod',
    ),
    origin(
      name='go-mod-043.mod',
      sha256='8449103b0d6aabffd91bf020bae39832d696963c8b32a080a2d92299083a71ef',
      url='https://proxy.golang.org/github.com/aws/aws-sdk-go-v2/internal/configsources/@v/v1.4.35.mod',
    ),
    origin(
      name='go-mod-044.mod',
      sha256='81aa39f1ea8e89f209b7578368e12335f10f6535930015d76249759b80e1f0cf',
      url='https://proxy.golang.org/github.com/aws/aws-sdk-go-v2/internal/endpoints/v2/@v/v2.7.35.mod',
    ),
    origin(
      name='go-mod-045.mod',
      sha256='cf3fa6d66b7c46bf46ecc0d882ee8488f33d2b93c1781ea8d0b7032c8ed3a887',
      url='https://proxy.golang.org/github.com/aws/aws-sdk-go-v2/internal/v4a/@v/v1.4.36.mod',
    ),
    origin(
      name='go-mod-046.mod',
      sha256='7b0004aed74ab3dd2982d5f972638c6e8da2b179ed11651404a23556c42aea7e',
      url='https://proxy.golang.org/github.com/aws/aws-sdk-go-v2/service/internal/accept-encoding/@v/v1.13.15.mod',
    ),
    origin(
      name='go-mod-047.mod',
      sha256='e999512c0ef2c002f011fc566b6558cea094dd9e9a5dd48d737f11682eb806f0',
      url='https://proxy.golang.org/github.com/aws/aws-sdk-go-v2/service/internal/checksum/@v/v1.9.28.mod',
    ),
    origin(
      name='go-mod-048.mod',
      sha256='2c8b78e1264b3cd6fb7f0242c4925d6ecaece15058262863460a649c62dfe9a6',
      url='https://proxy.golang.org/github.com/aws/aws-sdk-go-v2/service/internal/presigned-url/@v/v1.13.35.mod',
    ),
    origin(
      name='go-mod-049.mod',
      sha256='236cf65459ef4412d72d891a1c444667d25d193254a92e9e70a3d7638b1767da',
      url='https://proxy.golang.org/github.com/aws/aws-sdk-go-v2/service/internal/s3shared/@v/v1.19.36.mod',
    ),
    origin(
      name='go-mod-050.mod',
      sha256='af00f13b2cc41400b4abf6c3edc256dba5fae538e263018ceae0a9fef76e8d96',
      url='https://proxy.golang.org/github.com/aws/aws-sdk-go-v2/service/s3/@v/v1.106.5.mod',
    ),
    origin(
      name='go-mod-051.mod',
      sha256='b75d20240570d0b3eb299f870d563bfdee43ea900e36bd1e8773b5bd82477943',
      url='https://proxy.golang.org/github.com/aws/aws-sdk-go-v2/service/signin/@v/v1.5.4.mod',
    ),
    origin(
      name='go-mod-052.mod',
      sha256='8f4db90aac2529960af98130bdcacfc6d3b07c333e5fe832b95eaf00c6c7bb4c',
      url='https://proxy.golang.org/github.com/aws/aws-sdk-go-v2/service/sso/@v/v1.33.4.mod',
    ),
    origin(
      name='go-mod-053.mod',
      sha256='9f9e33e1658325bcfb8b2d13b6d66de2e88a865b8a1f5cb27dbf0f19ccdc38dd',
      url='https://proxy.golang.org/github.com/aws/aws-sdk-go-v2/service/ssooidc/@v/v1.38.4.mod',
    ),
    origin(
      name='go-mod-054.mod',
      sha256='5c905a5a3989045f5abdedffb55bc07a38deb25be4bef8169bbef3da1bb43af2',
      url='https://proxy.golang.org/github.com/aws/aws-sdk-go-v2/service/sts/@v/v1.45.4.mod',
    ),
    origin(
      name='go-mod-055.mod',
      sha256='77bb1f126ec520dade5c97d14a05deb9696fc29a853520b943aecd3849219e81',
      url='https://proxy.golang.org/github.com/aws/smithy-go/@v/v1.27.6.mod',
    ),
    origin(
      name='go-mod-056.mod',
      sha256='b13873ae7b76696e5d0ae101be9475154da4b394114a5b992daedfa34204b8b9',
      url='https://proxy.golang.org/github.com/bgentry/go-netrc/@v/v0.0.0-20140422174119-9fd32a8b3d3d.mod',
    ),
    origin(
      name='go-mod-057.mod',
      sha256='a090f8eaaf59cc2adf163299ebefe797e1dca3f6add2c8e88a6a3b90ba538b02',
      url='https://proxy.golang.org/github.com/cespare/xxhash/v2/@v/v2.3.0.mod',
    ),
    origin(
      name='go-mod-058.mod',
      sha256='462e66cb3899997dabcf946006c555f3bb4b14b9bd98e754e4d04e837320538b',
      url='https://proxy.golang.org/github.com/chainguard-dev/git-urls/@v/v1.0.2.mod',
    ),
    origin(
      name='go-mod-059.mod',
      sha256='4da50dc5179ea48dc7c55db78f05b4911047341ef749027b3969130edf1fd43b',
      url='https://proxy.golang.org/github.com/charmbracelet/colorprofile/@v/v0.4.3.mod',
    ),
    origin(
      name='go-mod-060.mod',
      sha256='f7e5b81ab8caff09a79575059afbdd4ae62a2d0b68f620b5448f91dbef71251a',
      url='https://proxy.golang.org/github.com/charmbracelet/ultraviolet/@v/v0.0.0-20260811164956-006e29f97886.mod',
    ),
    origin(
      name='go-mod-061.mod',
      sha256='94745b02f0437172bf3dd72d8059421cf95ce29f98e64d108ff6bc68e8602464',
      url='https://proxy.golang.org/github.com/charmbracelet/x/ansi/@v/v0.11.8.mod',
    ),
    origin(
      name='go-mod-062.mod',
      sha256='6df18166815b45f523a79580acfa95f12990a1568e6325f9d60b5825df952962',
      url='https://proxy.golang.org/github.com/charmbracelet/x/term/@v/v0.2.2.mod',
    ),
    origin(
      name='go-mod-063.mod',
      sha256='4094a8d0a57055f0bfb8a1191e69ee282e2de40d3ab7724cc134ca26fc02b9d1',
      url='https://proxy.golang.org/github.com/charmbracelet/x/termios/@v/v0.1.1.mod',
    ),
    origin(
      name='go-mod-064.mod',
      sha256='2256def13bee56024d8300ad8474563bb2b0d5f769ac9ca9f89868cab014b6e3',
      url='https://proxy.golang.org/github.com/charmbracelet/x/windows/@v/v0.2.2.mod',
    ),
    origin(
      name='go-mod-065.mod',
      sha256='643bf909351d7bc8ff29a8a7bb44cca11efe181ed66e5efe57d695bb023effb3',
      url='https://proxy.golang.org/github.com/clipperhouse/displaywidth/@v/v0.11.0.mod',
    ),
    origin(
      name='go-mod-066.mod',
      sha256='f3c5f4e4f9e7fb16aea5fd9dc5f24c3ff9c157b1a67576c0f2140117589507a0',
      url='https://proxy.golang.org/github.com/clipperhouse/uax29/v2/@v/v2.7.0.mod',
    ),
    origin(
      name='go-mod-067.zip',
      sha256='67b1278f1ffb4e4d783a390e48fe7396864650138e785d4b4bfca5914333f761',
      url='https://proxy.golang.org/github.com/clipperhouse/uax29/v2/@v/v2.7.0.zip',
    ),
    origin(
      name='go-mod-068.mod',
      sha256='2eeb15c166c5960d63e47e44432e12b93f1ab5ec997d6d61a0deb73d989ab5e5',
      url='https://proxy.golang.org/github.com/cloudflare/circl/@v/v1.6.3.mod',
    ),
    origin(
      name='go-mod-069.zip',
      sha256='9aed6385d52ccd66e0a3b8cc093b5f0e7744640485405dd08c8ef89ef6bbeb06',
      url='https://proxy.golang.org/github.com/cloudflare/circl/@v/v1.6.3.zip',
    ),
    origin(
      name='go-mod-070.mod',
      sha256='03ccdeb9f770bd5de2a0bc9f000878b08f52fa094b3f5e7e1b7390959b008f98',
      url='https://proxy.golang.org/github.com/cmaglie/easyjson/@v/v0.8.1.mod',
    ),
    origin(
      name='go-mod-071.zip',
      sha256='fa1b4935916897598fb46bf9e81a8e75119c23306e992b7abb70067e533b0af5',
      url='https://proxy.golang.org/github.com/cmaglie/easyjson/@v/v0.8.1.zip',
    ),
    origin(
      name='go-mod-072.mod',
      sha256='dc56c7f6c19ea1794fa60d3c3e4f1a8ed4f41996860ba5c96d0bed16dc9f3867',
      url='https://proxy.golang.org/github.com/cmaglie/pb/@v/v1.0.27.mod',
    ),
    origin(
      name='go-mod-073.zip',
      sha256='6e03cf580d18dd6c63d27f0b09759f43f5b63eb7a4d34d2691f94b03167e722d',
      url='https://proxy.golang.org/github.com/cmaglie/pb/@v/v1.0.27.zip',
    ),
    origin(
      name='go-mod-074.mod',
      sha256='6ca3a45f07732c4a65537a01eee4f8907d951bd7506401c693fca5eadb709e1b',
      url='https://proxy.golang.org/github.com/cncf/xds/go/@v/v0.0.0-20260202195803-dba9d589def2.mod',
    ),
    origin(
      name='go-mod-075.mod',
      sha256='72c859127c14b7ebc74374df5f5eb1b4b32175375503242040e7af99315066ef',
      url='https://proxy.golang.org/github.com/codeclysm/extract/v4/@v/v4.0.2.mod',
    ),
    origin(
      name='go-mod-076.zip',
      sha256='da546c62649826356402a84dd43f654831fddd7bd894f056e0465a3832ac6400',
      url='https://proxy.golang.org/github.com/codeclysm/extract/v4/@v/v4.0.2.zip',
    ),
    origin(
      name='go-mod-077.mod',
      sha256='bb81a9e2d14d9a586f0591853bdaad230d8cdf0d8d6ffa71dddae249ad573cc9',
      url='https://proxy.golang.org/github.com/cpuguy83/go-md2man/v2/@v/v2.0.6.mod',
    ),
    origin(
      name='go-mod-078.zip',
      sha256='b8059316e38bcfd28b69d2c2b32d34b9e800ccaa1ff4b5a61022cbe98fa7c710',
      url='https://proxy.golang.org/github.com/cpuguy83/go-md2man/v2/@v/v2.0.6.zip',
    ),
    origin(
      name='go-mod-079.mod',
      sha256='e4379d71c01e55315b6d827d67f36b4a5a1eb4a3bb2415e494ef4475ddbfcb40',
      url='https://proxy.golang.org/github.com/creack/goselect/@v/v0.1.2.mod',
    ),
    origin(
      name='go-mod-080.zip',
      sha256='262b2da154dc9a51a621fa66ebe9f6889f9396fe5833b9288e631b557fe581be',
      url='https://proxy.golang.org/github.com/creack/goselect/@v/v0.1.2.zip',
    ),
    origin(
      name='go-mod-081.mod',
      sha256='efa5407879bdd81110042fce16a5d05062c76762f0aacc392900b999446b7f01',
      url='https://proxy.golang.org/github.com/cyphar/filepath-securejoin/@v/v0.6.1.mod',
    ),
    origin(
      name='go-mod-082.zip',
      sha256='bb04848c968a45eb74ca7e9236d10579c4612b40cf5cd78203ee3f604b05f9e9',
      url='https://proxy.golang.org/github.com/cyphar/filepath-securejoin/@v/v0.6.1.zip',
    ),
    origin(
      name='go-mod-083.mod',
      sha256='bcb29393251237b79a17b6c19bf29134f43e8f438c3198988fcd461a1cdf05cc',
      url='https://proxy.golang.org/github.com/davecgh/go-spew/@v/v1.1.2-0.20180830191138-d8f796af33cc.mod',
    ),
    origin(
      name='go-mod-084.mod',
      sha256='73aef1ef62d6f6406c4047c4a5e7b18c0a075405f5e87d4fa0ee0fa1316390c6',
      url='https://proxy.golang.org/github.com/djherbis/buffer/@v/v1.2.0.mod',
    ),
    origin(
      name='go-mod-085.zip',
      sha256='86150488adfbf0930c8c1e82d1fb9703d27cc82ccc7d4f1e1fb3a4ba81069ee9',
      url='https://proxy.golang.org/github.com/djherbis/buffer/@v/v1.2.0.zip',
    ),
    origin(
      name='go-mod-086.mod',
      sha256='66e138866cc6d785c3a42f3bc759bcdcffa0344fe3f02aba19c01f234e62733a',
      url='https://proxy.golang.org/github.com/djherbis/nio/v3/@v/v3.0.1.mod',
    ),
    origin(
      name='go-mod-087.zip',
      sha256='4dc3ae0dda3d4afb62fc084731e4fef4bd708d2e07d9d4528977ffacff144022',
      url='https://proxy.golang.org/github.com/djherbis/nio/v3/@v/v3.0.1.zip',
    ),
    origin(
      name='go-mod-088.mod',
      sha256='369b6fa60dfc57254cc1baee2becffe594ec1b4ec4f63f46a3c714fb1e2eb107',
      url='https://proxy.golang.org/github.com/dlclark/regexp2/v2/@v/v2.7.1.mod',
    ),
    origin(
      name='go-mod-089.mod',
      sha256='55326f7264211d49b60a0d3e160e3537b366b58d04c92842e1e738dca20d913b',
      url='https://proxy.golang.org/github.com/dominikbraun/graph/@v/v0.23.0.mod',
    ),
    origin(
      name='go-mod-090.mod',
      sha256='4325999d0a6841031258a2561c22879d9fbdf77abc6b32a17b1cb6edf0810fb2',
      url='https://proxy.golang.org/github.com/dustin/go-humanize/@v/v1.0.1.mod',
    ),
    origin(
      name='go-mod-091.mod',
      sha256='fe1e4c5079f424345628b467ecc1ca396b0295eea9064e51c26f4fdc6c737a3f',
      url='https://proxy.golang.org/github.com/elliotchance/orderedmap/v3/@v/v3.1.1.mod',
    ),
    origin(
      name='go-mod-092.mod',
      sha256='0e157c7ef1975139b752696ba9058a5e96f51fc828e1e72a0942b1900652ce8e',
      url='https://proxy.golang.org/github.com/emirpasic/gods/@v/v1.18.1.mod',
    ),
    origin(
      name='go-mod-093.zip',
      sha256='1d75e291ac15cf9ca2fcd8bd24e2f7203abad319cd3622cd1b19db5c4fb9daa5',
      url='https://proxy.golang.org/github.com/emirpasic/gods/@v/v1.18.1.zip',
    ),
    origin(
      name='go-mod-094.mod',
      sha256='082f91401b525951f90765ae79a6137f6fd200ce2b532f8a8e443719a6d87ee0',
      url='https://proxy.golang.org/github.com/envoyproxy/go-control-plane/envoy/@v/v1.39.0.mod',
    ),
    origin(
      name='go-mod-095.mod',
      sha256='a6d1c9cd0c0384f119901637ace30d175f6c0a59b99035494f23ebef1ac0d03a',
      url='https://proxy.golang.org/github.com/envoyproxy/protoc-gen-validate/@v/v1.3.3.mod',
    ),
    origin(
      name='go-mod-096.mod',
      sha256='fea48cc3b2ed755595426699c1af8023cb61cb0fb1a477bafc78ca10750f6871',
      url='https://proxy.golang.org/github.com/fatih/color/@v/v1.19.0.mod',
    ),
    origin(
      name='go-mod-097.zip',
      sha256='694b4265dc678e2a65b196371d5a6ec4eed3739f12a16021dcd2f0c1355d0ec6',
      url='https://proxy.golang.org/github.com/fatih/color/@v/v1.19.0.zip',
    ),
    origin(
      name='go-mod-098.mod',
      sha256='e6c8e044418c809ceea7acbc002c297bd433ea635e0ac9e4fc2019c9bf895b6e',
      url='https://proxy.golang.org/github.com/felixge/httpsnoop/@v/v1.1.0.mod',
    ),
    origin(
      name='go-mod-099.mod',
      sha256='7f66141649a948423ba88d648bf44b111bdf72f556cd55d01dea8a50fcbe287f',
      url='https://proxy.golang.org/github.com/fsnotify/fsnotify/@v/v1.10.1.mod',
    ),
    origin(
      name='go-mod-100.zip',
      sha256='b2c6a334e0d518da2e046066bdd9da34cb26bad6df9f17701802d3de522ab016',
      url='https://proxy.golang.org/github.com/fsnotify/fsnotify/@v/v1.10.1.zip',
    ),
    origin(
      name='go-mod-101.mod',
      sha256='2f4d530de5e356bc1bf1510110d9ca0406d323b6cb941978e1dd7311d418ba8f',
      url='https://proxy.golang.org/github.com/go-git/gcfg/@v/v1.5.1-0.20230307220236-3a3c6141e376.mod',
    ),
    origin(
      name='go-mod-102.zip',
      sha256='4cd67689e108cfd654591c4a7f693ac5110634a73dabc12686fb07854556c480',
      url='https://proxy.golang.org/github.com/go-git/gcfg/@v/v1.5.1-0.20230307220236-3a3c6141e376.zip',
    ),
    origin(
      name='go-mod-103.mod',
      sha256='ca36abc546e8898d5bf3fc5eda190d6f3da852e88c66ec90406bd0cd51c84691',
      url='https://proxy.golang.org/github.com/go-git/go-billy/v5/@v/v5.9.2.mod',
    ),
    origin(
      name='go-mod-104.zip',
      sha256='9974a305102f61aca7626622e24d9dbe307d7b62c1e690be648af326c1f274af',
      url='https://proxy.golang.org/github.com/go-git/go-billy/v5/@v/v5.9.2.zip',
    ),
    origin(
      name='go-mod-105.mod',
      sha256='a311444e53edee7d44ab3d0ebb5d16c1bad89ee8e8d4e51cbd9d98fc8b0b03d3',
      url='https://proxy.golang.org/github.com/go-git/go-git/v5/@v/v5.19.3.mod',
    ),
    origin(
      name='go-mod-106.zip',
      sha256='7c4113f00a23f361a6e8b5063f981f09a981686e374271ab6dd5a613ee4fe763',
      url='https://proxy.golang.org/github.com/go-git/go-git/v5/@v/v5.19.3.zip',
    ),
    origin(
      name='go-mod-107.mod',
      sha256='e069e6002d29495b8c2dc6cf0d3b56a075ec5be7abb6c2eb1a1c0845cb66b8b3',
      url='https://proxy.golang.org/github.com/go-jose/go-jose/v4/@v/v4.1.4.mod',
    ),
    origin(
      name='go-mod-108.mod',
      sha256='c496f30d700f02b49a1b50bc2486a27c2f74df3dce75d9db6d2d43975b381727',
      url='https://proxy.golang.org/github.com/go-logr/logr/@v/v1.4.4.mod',
    ),
    origin(
      name='go-mod-109.mod',
      sha256='0812160f77474d8dbf692b7caaee7fd5508448c705d9b54b5a3496ac44468c2c',
      url='https://proxy.golang.org/github.com/go-logr/stdr/@v/v1.2.2.mod',
    ),
    origin(
      name='go-mod-110.mod',
      sha256='60d8053fb51eef51ba227e2f65038ee559ed68df7430e63d11314237a1180fdc',
      url='https://proxy.golang.org/github.com/go-task/slim-sprig/v3/@v/v3.0.0.mod',
    ),
    origin(
      name='go-mod-111.mod',
      sha256='3929b8fb17bcc25250dab94c1c66b429984054b62481d92fdc3db0ccabb3316c',
      url='https://proxy.golang.org/github.com/go-task/task/v3/@v/v3.53.1.mod',
    ),
    origin(
      name='go-mod-112.mod',
      sha256='7477aaa0ce221a42d14451d71c52001663363d5d0161df354dd4c38e98a791b5',
      url='https://proxy.golang.org/github.com/go-task/template/@v/v0.2.0.mod',
    ),
    origin(
      name='go-mod-113.mod',
      sha256='5393fe364f1a200c6a84ee2c7bf727f02c9e0b1f844ca13b188ca925f4718b08',
      url='https://proxy.golang.org/github.com/go-viper/mapstructure/v2/@v/v2.4.0.mod',
    ),
    origin(
      name='go-mod-114.zip',
      sha256='33e0398e34eca4b1b8c9d91318dd3be871811aee6e2ababc82c02280dcca296a',
      url='https://proxy.golang.org/github.com/go-viper/mapstructure/v2/@v/v2.4.0.zip',
    ),
    origin(
      name='go-mod-115.mod',
      sha256='bdfc52910b30c33b6a6aa0c1f93e694c9fafac60911373644279a10c7fa56f8b',
      url='https://proxy.golang.org/github.com/goccy/go-json/@v/v0.11.2.mod',
    ),
    origin(
      name='go-mod-116.zip',
      sha256='74950d7475e8a68137688472f468bf7756cbd0a171f47a4ce4dba88fe57e60e2',
      url='https://proxy.golang.org/github.com/goccy/go-json/@v/v0.11.2.zip',
    ),
    origin(
      name='go-mod-117.mod',
      sha256='cc84b18e3fc7541089d546a03e1430cc5de9f40d0612b7c1f3f48232a0e2cebe',
      url='https://proxy.golang.org/github.com/gofrs/uuid/v5/@v/v5.5.1.mod',
    ),
    origin(
      name='go-mod-118.zip',
      sha256='1f3a1af9f73c5934482bccfeb3bca76779d0ea6668e1f21d7e8771052c6c8ada',
      url='https://proxy.golang.org/github.com/gofrs/uuid/v5/@v/v5.5.1.zip',
    ),
    origin(
      name='go-mod-119.mod',
      sha256='4e019acbe58a7af43d2316b6f825797636072cb48c31ea6ff7aae7d75ad51a89',
      url='https://proxy.golang.org/github.com/golang/groupcache/@v/v0.0.0-20241129210726-2c02b8208cf8.mod',
    ),
    origin(
      name='go-mod-120.zip',
      sha256='163367355442a630b12b0b452892cd98e99fcfdf7e40b68d358be73479cc1c23',
      url='https://proxy.golang.org/github.com/golang/groupcache/@v/v0.0.0-20241129210726-2c02b8208cf8.zip',
    ),
    origin(
      name='go-mod-121.mod',
      sha256='47d4257200a74c3210f4bf07264f3a27eb39817ff01e24d92cc069dfb421325b',
      url='https://proxy.golang.org/github.com/google/s2a-go/@v/v0.1.9.mod',
    ),
    origin(
      name='go-mod-122.mod',
      sha256='73da47b6338b00a082fd451aa35a3273d3adc09b8e9bba98dab01091e402af6e',
      url='https://proxy.golang.org/github.com/google/uuid/@v/v1.6.0.mod',
    ),
    origin(
      name='go-mod-123.mod',
      sha256='cd84f86fd5b3ca10cd8c7f6ba2a603592d8cada3956d77f08d7cef2cfd19d73d',
      url='https://proxy.golang.org/github.com/googleapis/enterprise-certificate-proxy/@v/v0.3.20.mod',
    ),
    origin(
      name='go-mod-124.mod',
      sha256='c882cc790dee3a48c1e4cdfc6d09f6dd5d7c8cdb9ad70433afd32a35dcea2d49',
      url='https://proxy.golang.org/github.com/googleapis/gax-go/v2/@v/v2.23.0.mod',
    ),
    origin(
      name='go-mod-125.mod',
      sha256='822e086ea76ccf0b88395458eac8ab5abed21dd63599df82d3d46d6898beba48',
      url='https://proxy.golang.org/github.com/h2non/filetype/@v/v1.1.3.mod',
    ),
    origin(
      name='go-mod-126.zip',
      sha256='7ed1f569442848fb3f6bc43592da0b14797057cd60a0c9833ceb15ddb8c118e9',
      url='https://proxy.golang.org/github.com/h2non/filetype/@v/v1.1.3.zip',
    ),
    origin(
      name='go-mod-127.mod',
      sha256='1c2d46d634c1546539ca7beb309ca0bf935fe815dd1de067e02f2d8974e9c8e0',
      url='https://proxy.golang.org/github.com/hashicorp/aws-sdk-go-base/v2/@v/v2.0.0-beta.74.mod',
    ),
    origin(
      name='go-mod-128.mod',
      sha256='93985e11af40e6301f25d7f83cc4032d2d6d22f338aee277471a89364c700b29',
      url='https://proxy.golang.org/github.com/hashicorp/errwrap/@v/v1.1.0.mod',
    ),
    origin(
      name='go-mod-129.mod',
      sha256='5f02d28672d1bc0c8ea1fc95699582c7595495b4f8606bd551591cebe3daa011',
      url='https://proxy.golang.org/github.com/hashicorp/go-cleanhttp/@v/v0.5.2.mod',
    ),
    origin(
      name='go-mod-130.mod',
      sha256='b9393cd0f322a039edf302ab4ab669dffa54eb681f7eeb61bc6a96321fbaa395',
      url='https://proxy.golang.org/github.com/hashicorp/go-getter/@v/v1.8.8.mod',
    ),
    origin(
      name='go-mod-131.mod',
      sha256='6b44c7b8cf8c5ec59df682c5e882d5daf4d4a2f036a98f9e5add13919bc22d0d',
      url='https://proxy.golang.org/github.com/hashicorp/go-multierror/@v/v1.1.1.mod',
    ),
    origin(
      name='go-mod-132.mod',
      sha256='eaae97e899a62e9c8e02ac5d173c3ab6834385fc18ef89b6dcbdf6986bab3ed1',
      url='https://proxy.golang.org/github.com/hashicorp/go-version/@v/v1.9.0.mod',
    ),
    origin(
      name='go-mod-133.mod',
      sha256='1c1b15911aa8a0bd5cd0f6670ec23d1086496f3615fdf53306aff2b476ce9be1',
      url='https://proxy.golang.org/github.com/inconshreveable/mousetrap/@v/v1.1.0.mod',
    ),
    origin(
      name='go-mod-134.mod',
      sha256='2edee0bf6270946be74e2f08bfe24b77647ff9998f1d1e6a95f4e202c91dde05',
      url='https://proxy.golang.org/github.com/itchyny/gojq/@v/v0.12.8.mod',
    ),
    origin(
      name='go-mod-135.mod',
      sha256='c2c012a5b46a8917d4eec6db20dcae1b39bb023dce55e18f15461cdff129f0c6',
      url='https://proxy.golang.org/github.com/itchyny/timefmt-go/@v/v0.1.3.mod',
    ),
    origin(
      name='go-mod-136.mod',
      sha256='e3ef3b37b30a0e4322bb36d30769363a0d43bf462ccdda464fa63862d1694f97',
      url='https://proxy.golang.org/github.com/jbenet/go-context/@v/v0.0.0-20150711004518-d14ea06fba99.mod',
    ),
    origin(
      name='go-mod-137.zip',
      sha256='4cd0955abeea43dc4b5a08b8769e696109e0376f2a113a9b8eff13cc90cac1c7',
      url='https://proxy.golang.org/github.com/jbenet/go-context/@v/v0.0.0-20150711004518-d14ea06fba99.zip',
    ),
    origin(
      name='go-mod-138.mod',
      sha256='17bf16ae5dcbf139150e383764b63c8a60434f3b0c07400ef31d24b2cfabaab5',
      url='https://proxy.golang.org/github.com/joho/godotenv/@v/v1.5.1.mod',
    ),
    origin(
      name='go-mod-139.mod',
      sha256='b5027a67f5c127bb46b9ffac9d35a333b1df71cfc220e7196a7993e16a10a2b2',
      url='https://proxy.golang.org/github.com/josharian/intern/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-140.zip',
      sha256='5679bfd11c14adccdb45bd1a0f9cf4b445b95caeed6fb507ba96ecced11c248d',
      url='https://proxy.golang.org/github.com/josharian/intern/@v/v1.0.0.zip',
    ),
    origin(
      name='go-mod-141.mod',
      sha256='a0f299077c3073af3cec38a062d0043972cc39099d465a3f5aa0757a6cc7d6f2',
      url='https://proxy.golang.org/github.com/juju/errors/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-142.zip',
      sha256='173184fb7ca66d681a8ba3ced7446ea22a4e4fa125f0fd39c587a545e1184fcd',
      url='https://proxy.golang.org/github.com/juju/errors/@v/v1.0.0.zip',
    ),
    origin(
      name='go-mod-143.mod',
      sha256='db24070f361d15c52201a0bbc0f4716e0cf540e49bd7fbb36844c5912f9793cf',
      url='https://proxy.golang.org/github.com/kevinburke/ssh_config/@v/v1.2.0.mod',
    ),
    origin(
      name='go-mod-144.zip',
      sha256='9ddb8038a222880f96080264a314a205deea58a0b9db9c6d314e79e085f02ec3',
      url='https://proxy.golang.org/github.com/kevinburke/ssh_config/@v/v1.2.0.zip',
    ),
    origin(
      name='go-mod-145.mod',
      sha256='0d4e90d99acbc19eea5706e7390f8c925b26b1f5861385bb4f1321d454a1d48c',
      url='https://proxy.golang.org/github.com/klauspost/compress/@v/v1.20.3.mod',
    ),
    origin(
      name='go-mod-146.zip',
      sha256='1eb710a814c44bf21332a512a19f496fb5c489ca8eb72244bb9c49f80900848f',
      url='https://proxy.golang.org/github.com/klauspost/compress/@v/v1.20.3.zip',
    ),
    origin(
      name='go-mod-147.mod',
      sha256='4bd71f7c099dbf6aa86987c62ab49004366200ace82b8cf557694ccb3ddbed2d',
      url='https://proxy.golang.org/github.com/klauspost/cpuid/v2/@v/v2.4.0.mod',
    ),
    origin(
      name='go-mod-148.mod',
      sha256='78351a40af761795f66c64a77a8a069f8d1529a00bb32a381ea44814263a8910',
      url='https://proxy.golang.org/github.com/klauspost/pgzip/@v/v1.2.6.mod',
    ),
    origin(
      name='go-mod-149.mod',
      sha256='545ea7a44f1b9165058278918dcd540e58964422a9e1d4ee94e97cd3447e49a0',
      url='https://proxy.golang.org/github.com/leonelquinteros/gotext/@v/v1.7.2.mod',
    ),
    origin(
      name='go-mod-150.zip',
      sha256='4c01b94fd68ece10bea56ce49f37de834907ebff69a84b21e4b487511488859f',
      url='https://proxy.golang.org/github.com/leonelquinteros/gotext/@v/v1.7.2.zip',
    ),
    origin(
      name='go-mod-151.mod',
      sha256='84f9c38e9884ab013c837cb16aee139500d3d5c6ccab02439881db2ecf28f660',
      url='https://proxy.golang.org/github.com/lucasb-eyer/go-colorful/@v/v1.4.1.mod',
    ),
    origin(
      name='go-mod-152.mod',
      sha256='fbc4b866acfc0bde2e87adbd63c927c831546abf0ba69befee40342e24617399',
      url='https://proxy.golang.org/github.com/marcinbor85/gohex/@v/v0.1.0.mod',
    ),
    origin(
      name='go-mod-153.zip',
      sha256='d8947aaa85006ae850e49119008afc97ad2e2d33a67bdb7a7b7e0a4c69424732',
      url='https://proxy.golang.org/github.com/marcinbor85/gohex/@v/v0.1.0.zip',
    ),
    origin(
      name='go-mod-154.mod',
      sha256='c199aee551968c8290b917524e0b232a862790a4831b0ed4cb43687e8c08aa18',
      url='https://proxy.golang.org/github.com/mattn/go-colorable/@v/v0.1.16.mod',
    ),
    origin(
      name='go-mod-155.zip',
      sha256='1b43236db9dc34e69edf02373e3ba86c058cc34c672f3e3610425cadcf6efd57',
      url='https://proxy.golang.org/github.com/mattn/go-colorable/@v/v0.1.16.zip',
    ),
    origin(
      name='go-mod-156.mod',
      sha256='41b885f68c2fa4dfb26a8ffa30d095a931b27699b6b2b1974af3949400dc060f',
      url='https://proxy.golang.org/github.com/mattn/go-isatty/@v/v0.0.24.mod',
    ),
    origin(
      name='go-mod-157.zip',
      sha256='4fcffec0bae0ad4af7bf96e2497a817d85de64af19ffe31d82bda362148234b8',
      url='https://proxy.golang.org/github.com/mattn/go-isatty/@v/v0.0.24.zip',
    ),
    origin(
      name='go-mod-158.mod',
      sha256='9091c793e255036ba8ced617fa3225972a745eaee5cad4cf264c1576e5c1347e',
      url='https://proxy.golang.org/github.com/mattn/go-runewidth/@v/v0.0.27.mod',
    ),
    origin(
      name='go-mod-159.zip',
      sha256='78b1690bd2506faeeecff9cce615e5710c12fe25a5393abe3c2503d0ea4ee2ea',
      url='https://proxy.golang.org/github.com/mattn/go-runewidth/@v/v0.0.27.zip',
    ),
    origin(
      name='go-mod-160.mod',
      sha256='ec2c40e2ac86bdd92d64a25589ddeef65227789a8f428bede86bdc42064f60f1',
      url='https://proxy.golang.org/github.com/mitchellh/go-homedir/@v/v1.1.0.mod',
    ),
    origin(
      name='go-mod-161.mod',
      sha256='b591c83f298313dee036157f8e6345e8db5b531d242c7298f95a9959fbc02350',
      url='https://proxy.golang.org/github.com/mitchellh/hashstructure/v2/@v/v2.0.2.mod',
    ),
    origin(
      name='go-mod-162.mod',
      sha256='4343f36dcc06d4ce4e170190062b5d224ff5be831f742531ec27a3d709378fe1',
      url='https://proxy.golang.org/github.com/muesli/cancelreader/@v/v0.2.2.mod',
    ),
    origin(
      name='go-mod-163.mod',
      sha256='72b2ddd20583039d110a50147c63fd1e419a5c4acc1ba8f28881f1df4486abae',
      url='https://proxy.golang.org/github.com/pelletier/go-toml/v2/@v/v2.4.3.mod',
    ),
    origin(
      name='go-mod-164.zip',
      sha256='bc0de16d4942df8503be13bde0447e0b7ce1694f3bb1b840f485ce839f8974cf',
      url='https://proxy.golang.org/github.com/pelletier/go-toml/v2/@v/v2.4.3.zip',
    ),
    origin(
      name='go-mod-165.mod',
      sha256='d32329505d5af04449fe6ba227a97d170e0c98a99c123bf7908ac4ff44ae0f4b',
      url='https://proxy.golang.org/github.com/pierrec/lz4/v4/@v/v4.1.27.mod',
    ),
    origin(
      name='go-mod-166.mod',
      sha256='3eeda8551e3e293424ee4cc529d10432d06d7a68b77d90aa534f64ba54cc5454',
      url='https://proxy.golang.org/github.com/pjbgf/sha1cd/@v/v0.7.0.mod',
    ),
    origin(
      name='go-mod-167.zip',
      sha256='5d641862b1f2ba4f19d99089a973663378dc446b1b42d6d381c5be8300fe5bd6',
      url='https://proxy.golang.org/github.com/pjbgf/sha1cd/@v/v0.7.0.zip',
    ),
    origin(
      name='go-mod-168.mod',
      sha256='5ebada97b499ce8dc3bf84924f9a523acb4ff279a5782dec9618a007a8adef65',
      url='https://proxy.golang.org/github.com/planetscale/vtprotobuf/@v/v0.6.1-0.20250313105119-ba97887b0a25.mod',
    ),
    origin(
      name='go-mod-169.mod',
      sha256='97ea44015ee19f41de7943eb9099b12f2561f17683089e342d93f35af631687d',
      url='https://proxy.golang.org/github.com/puzpuzpuz/xsync/v4/@v/v4.5.0.mod',
    ),
    origin(
      name='go-mod-170.mod',
      sha256='1c958cd95ae203ded762450d2e9bb5867ed3b77c524601044d0096de78d5b16b',
      url='https://proxy.golang.org/github.com/rifflock/lfshook/@v/v0.0.0-20180920164130-b9218ef580f5.mod',
    ),
    origin(
      name='go-mod-171.zip',
      sha256='a87cdcd6d4f0d078c6c70d2b2b4cafd17af68fbd0975a08b75b7888482e884cc',
      url='https://proxy.golang.org/github.com/rifflock/lfshook/@v/v0.0.0-20180920164130-b9218ef580f5.zip',
    ),
    origin(
      name='go-mod-172.mod',
      sha256='a1e174890fc9f252450211fadeb53756f9cf5ab7b19697765f9fb255f81ea898',
      url='https://proxy.golang.org/github.com/rivo/uniseg/@v/v0.4.7.mod',
    ),
    origin(
      name='go-mod-173.mod',
      sha256='1ffa3f3c1d2ad9d40513af6610c21d52ae2839628679854df421212f6a29ec27',
      url='https://proxy.golang.org/github.com/rogpeppe/go-internal/@v/v1.16.0.mod',
    ),
    origin(
      name='go-mod-174.mod',
      sha256='c39547cce6e866e8cfa395d2937bce30801cd07f0b901c2133248f1fba12f58d',
      url='https://proxy.golang.org/github.com/russross/blackfriday/v2/@v/v2.1.0.mod',
    ),
    origin(
      name='go-mod-175.zip',
      sha256='7852750d58a053ce38b01f2c203208817564f552ebf371b2b630081d7004c6ae',
      url='https://proxy.golang.org/github.com/russross/blackfriday/v2/@v/v2.1.0.zip',
    ),
    origin(
      name='go-mod-176.mod',
      sha256='61f9956a081c0abc80468039819c9bc5c1d51236b48f864bce6540cf0e5cbfa4',
      url='https://proxy.golang.org/github.com/sagikazarmark/locafero/@v/v0.11.0.mod',
    ),
    origin(
      name='go-mod-177.zip',
      sha256='6c2a9bdf9567f63caebf47694d94acd4350b1d4d69f13c3188f4e7e82939f6a5',
      url='https://proxy.golang.org/github.com/sagikazarmark/locafero/@v/v0.11.0.zip',
    ),
    origin(
      name='go-mod-178.mod',
      sha256='e585a1d481d27b2bc8702b148814d8175d03af30a3d9989f130bf2dfe7ad9839',
      url='https://proxy.golang.org/github.com/sajari/fuzzy/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-179.mod',
      sha256='d223b999e8a0b29f5e15e5857c0b8a02691c99ebafe578bebe1ed2582645a3b6',
      url='https://proxy.golang.org/github.com/schollz/closestmatch/@v/v2.1.0+incompatible.mod',
    ),
    origin(
      name='go-mod-180.zip',
      sha256='f267729efc7a639bb816e2586a17237a8c8e7ff327c0c3dd58766d1433ad2d3a',
      url='https://proxy.golang.org/github.com/schollz/closestmatch/@v/v2.1.0+incompatible.zip',
    ),
    origin(
      name='go-mod-181.mod',
      sha256='1eb393c3f9006362fe3044798890e578af6ae6d69270aaf3eb9bfe819ce654db',
      url='https://proxy.golang.org/github.com/sergi/go-diff/@v/v1.4.0.mod',
    ),
    origin(
      name='go-mod-182.zip',
      sha256='63aef1860b251af1421ba0a014a6bb08a60833f13f948f3d88d66754bb484f53',
      url='https://proxy.golang.org/github.com/sergi/go-diff/@v/v1.4.0.zip',
    ),
    origin(
      name='go-mod-183.mod',
      sha256='0ae1e8f2e690807fd54e3c2e3cb8326815baa54dbb2b0bf7798c73f3ec061c48',
      url='https://proxy.golang.org/github.com/sirupsen/logrus/@v/v1.10.2.mod',
    ),
    origin(
      name='go-mod-184.zip',
      sha256='73a40737da86682dd536ec2c87dff0f589eeeed81873362b08ed009818747b52',
      url='https://proxy.golang.org/github.com/sirupsen/logrus/@v/v1.10.2.zip',
    ),
    origin(
      name='go-mod-185.mod',
      sha256='4e2e8c8fb6480444d3a596a69ddf927b5e9a413f1a3299604358d2840b647398',
      url='https://proxy.golang.org/github.com/skeema/knownhosts/@v/v1.3.1.mod',
    ),
    origin(
      name='go-mod-186.zip',
      sha256='bbd159b7a713d141dd0a74cbd7df71505987050dcfd211d9e2dccb087bae8ba5',
      url='https://proxy.golang.org/github.com/skeema/knownhosts/@v/v1.3.1.zip',
    ),
    origin(
      name='go-mod-187.mod',
      sha256='1a03e9553a071b4371a6e72483b440fda7b591693403531d090286da73c7d1fc',
      url='https://proxy.golang.org/github.com/sourcegraph/conc/@v/v0.3.1-0.20240121214520-5f936abd7ae8.mod',
    ),
    origin(
      name='go-mod-188.zip',
      sha256='6db56fe285f78ba994a77d676d790b1db85a47cc8948a42d4c2f6ca6200b9413',
      url='https://proxy.golang.org/github.com/sourcegraph/conc/@v/v0.3.1-0.20240121214520-5f936abd7ae8.zip',
    ),
    origin(
      name='go-mod-189.mod',
      sha256='b9ecbcbeeccb9da252f2b75a7f05a10c21f874a448a5e1294f115e47ba893e22',
      url='https://proxy.golang.org/github.com/spf13/afero/@v/v1.15.0.mod',
    ),
    origin(
      name='go-mod-190.zip',
      sha256='d03a0bbce87eeaa1c23f0c0276707bb2d59f46efee875d7d7f1d570201be6e1f',
      url='https://proxy.golang.org/github.com/spf13/afero/@v/v1.15.0.zip',
    ),
    origin(
      name='go-mod-191.mod',
      sha256='fef5e4baa2ea6235860469e13b663f5fb26a7047983e05fdb3bf60ea843530f1',
      url='https://proxy.golang.org/github.com/spf13/cast/@v/v1.10.0.mod',
    ),
    origin(
      name='go-mod-192.zip',
      sha256='7c7ba27f9979ada980c2a69f6b2fdf7b4ce1f2b766e245c0a4716f546ad7ddce',
      url='https://proxy.golang.org/github.com/spf13/cast/@v/v1.10.0.zip',
    ),
    origin(
      name='go-mod-193.mod',
      sha256='cc6098fd1118fb3bb349c72bcd6e9c665d3a1b2a516ea9807ee24521ad2ddf8c',
      url='https://proxy.golang.org/github.com/spf13/cobra/@v/v1.10.2.mod',
    ),
    origin(
      name='go-mod-194.zip',
      sha256='a00aae6fcd631e0fde52c98604452ff70e1b73c3b8a560d68db15aff5e26872d',
      url='https://proxy.golang.org/github.com/spf13/cobra/@v/v1.10.2.zip',
    ),
    origin(
      name='go-mod-195.mod',
      sha256='16c6dfc0eb58eb3c9113ce197d460c6725c647e4688ac26d31c8ed69f1ebbc68',
      url='https://proxy.golang.org/github.com/spf13/pflag/@v/v1.0.10.mod',
    ),
    origin(
      name='go-mod-196.zip',
      sha256='a246b8c9d3daa87d6c634cdfee1bdf7fa53d5817eeef4fa0c6da43edd12de4ca',
      url='https://proxy.golang.org/github.com/spf13/pflag/@v/v1.0.10.zip',
    ),
    origin(
      name='go-mod-197.mod',
      sha256='671ff6030ff3b0300240c833789512a5b8819cee89a819db7bb20a6a44906b29',
      url='https://proxy.golang.org/github.com/spf13/viper/@v/v1.21.0.mod',
    ),
    origin(
      name='go-mod-198.zip',
      sha256='4096e4ccdbb74027c49f0dfede6d67193053b0d1c1ecce57543cf3dacc7b249e',
      url='https://proxy.golang.org/github.com/spf13/viper/@v/v1.21.0.zip',
    ),
    origin(
      name='go-mod-199.mod',
      sha256='f37ce8ffb796dae0df025ad6ad6f1bf6e36e6c202aaeccd6b040c865f80c4cd0',
      url='https://proxy.golang.org/github.com/spiffe/go-spiffe/v2/@v/v2.8.1.mod',
    ),
    origin(
      name='go-mod-200.mod',
      sha256='6791b5edf7bd0ad12f53a046718d24b3a395191419167aa0bda604e866892cc5',
      url='https://proxy.golang.org/github.com/stretchr/objx/@v/v0.5.3.mod',
    ),
    origin(
      name='go-mod-201.mod',
      sha256='a6aa921ea6dedc1cbb384d3c1b79c58b6e5d6ce26d13b786ec60a99809ae1daa',
      url='https://proxy.golang.org/github.com/stretchr/testify/@v/v1.12.1.mod',
    ),
    origin(
      name='go-mod-202.mod',
      sha256='8b2d8bc78b5def106360867a82ad82c5a4e9de93542f0a207087bb38384f55bf',
      url='https://proxy.golang.org/github.com/subosito/gotenv/@v/v1.6.0.mod',
    ),
    origin(
      name='go-mod-203.zip',
      sha256='142db3dd2328e744c157e85cf3291d027013b79f92a45984f860fe38bc0f1f8d',
      url='https://proxy.golang.org/github.com/subosito/gotenv/@v/v1.6.0.zip',
    ),
    origin(
      name='go-mod-204.mod',
      sha256='87c94d712e942f7c983b12eed5f3dc244014e17253f21f882c6b4d9d44467c30',
      url='https://proxy.golang.org/github.com/u-root/u-root/@v/v0.16.0.mod',
    ),
    origin(
      name='go-mod-205.mod',
      sha256='397f39997810b09538441accd2343d71bad78943c4f224939740580a2f45a6c3',
      url='https://proxy.golang.org/github.com/u-root/uio/@v/v0.0.0-20240224005618-d2acac8f3701.mod',
    ),
    origin(
      name='go-mod-206.mod',
      sha256='2e46a9bedbed1417b347937057054c463a5e9ab62f4ffbd512d9c8bb76e98db2',
      url='https://proxy.golang.org/github.com/ulikunitz/xz/@v/v0.5.17.mod',
    ),
    origin(
      name='go-mod-207.zip',
      sha256='14fd36aba2f4bae6ed85e8b8b2269f3fe5743dc3b6e3d73a3ef7469f20d5cc5e',
      url='https://proxy.golang.org/github.com/ulikunitz/xz/@v/v0.5.17.zip',
    ),
    origin(
      name='go-mod-208.mod',
      sha256='1ce1cc509889b738c1f63dbfcc5ad522ceb63272d9deff6eef7499ed301aa125',
      url='https://proxy.golang.org/github.com/xanzy/ssh-agent/@v/v0.3.3.mod',
    ),
    origin(
      name='go-mod-209.zip',
      sha256='19a86c2623b20cc98687bddd89e3f023db0ca51c8bc9e38b9ad9c56e5b7d110d',
      url='https://proxy.golang.org/github.com/xanzy/ssh-agent/@v/v0.3.3.zip',
    ),
    origin(
      name='go-mod-210.mod',
      sha256='a97ded77d2029dcadd1f696ba09a2eda15f129a1bea5194274bcb61aee75b5d9',
      url='https://proxy.golang.org/github.com/xeipuuv/gojsonpointer/@v/v0.0.0-20180127040702-4e3ac2762d5f.mod',
    ),
    origin(
      name='go-mod-211.mod',
      sha256='2970656211ecb91988833502dbe64c5f375f31b2f8bb6daa6fc71ee5c0855044',
      url='https://proxy.golang.org/github.com/xeipuuv/gojsonreference/@v/v0.0.0-20180127040603-bd5ef7bd5415.mod',
    ),
    origin(
      name='go-mod-212.mod',
      sha256='b41c940caaab3bb3c1af6d275ccb4716989084a1f3c5c5fe4757f8651de5afc2',
      url='https://proxy.golang.org/github.com/xeipuuv/gojsonschema/@v/v1.2.0.mod',
    ),
    origin(
      name='go-mod-213.mod',
      sha256='719d53397f5ee7a2a8a47b06acd9ddae063cbe3d6caf38edeca477c2d1fe2cce',
      url='https://proxy.golang.org/github.com/xo/terminfo/@v/v0.0.0-20220910002029-abceb7e1c41e.mod',
    ),
    origin(
      name='go-mod-214.mod',
      sha256='c0ffb54a842e7143f079c321e74206d65f35cb39e19d2a0996cfef914e28c3f4',
      url='https://proxy.golang.org/github.com/zeebo/xxh3/@v/v1.1.0.mod',
    ),
    origin(
      name='go-mod-215.mod',
      sha256='f2d248b52f09159c206b1737dc1a9ac78336109c0c3d5cc007096f15f5e062da',
      url='https://proxy.golang.org/go.bug.st/downloader/v3/@v/v3.0.1.mod',
    ),
    origin(
      name='go-mod-216.zip',
      sha256='8af6ec3bada9e471365e37905ce73c8d4a341adda47531fb3df5255300aa06fc',
      url='https://proxy.golang.org/go.bug.st/downloader/v3/@v/v3.0.1.zip',
    ),
    origin(
      name='go-mod-217.mod',
      sha256='239dddb7721e4cbe78543e22507e71ea244cc07c549594fc62db6d6817f41bc6',
      url='https://proxy.golang.org/go.bug.st/f/@v/v0.5.0.mod',
    ),
    origin(
      name='go-mod-218.zip',
      sha256='c92a62ea238f5d38c6b8ece7a47b521bab504f17e75062bcd25f33640c6e2e9a',
      url='https://proxy.golang.org/go.bug.st/f/@v/v0.5.0.zip',
    ),
    origin(
      name='go-mod-219.mod',
      sha256='092ed6ebdebe38d110abfcef5434d3dfbe1ed25279a3acbeddaced4523ecea0b',
      url='https://proxy.golang.org/go.bug.st/relaxed-semver/@v/v0.15.0.mod',
    ),
    origin(
      name='go-mod-220.zip',
      sha256='5c7eaaefb759a38651105d8bfdf506f9821f4aeda5851f0ed28521504baaaa03',
      url='https://proxy.golang.org/go.bug.st/relaxed-semver/@v/v0.15.0.zip',
    ),
    origin(
      name='go-mod-221.mod',
      sha256='4a8d4fcd60f0e80891b0eb060596d18121d8d67672f75234c0be74b7163fbb41',
      url='https://proxy.golang.org/go.bug.st/serial/@v/v1.6.4.mod',
    ),
    origin(
      name='go-mod-222.zip',
      sha256='4d529616edc9d0ae1213c7bdf76ff45b2c269561262d958f8113993fde38fd49',
      url='https://proxy.golang.org/go.bug.st/serial/@v/v1.6.4.zip',
    ),
    origin(
      name='go-mod-223.mod',
      sha256='2742d1c40a3bcf2cd732b1e8d1a265f414f29d9ec44edf212c54953b9b4b69af',
      url='https://proxy.golang.org/go.bug.st/testifyjson/@v/v1.3.0.mod',
    ),
    origin(
      name='go-mod-224.mod',
      sha256='6c4d2df014d59fd6555897fd4e5bbc0316e8df4c737fbfdde5cd119fdefeeea9',
      url='https://proxy.golang.org/go.opentelemetry.io/auto/sdk/@v/v1.2.1.mod',
    ),
    origin(
      name='go-mod-225.mod',
      sha256='d40ae271940927778bd042a5a6e62728b133346cbc63eca0f1509a1ad3a5166b',
      url='https://proxy.golang.org/go.opentelemetry.io/contrib/detectors/gcp/@v/v1.45.0.mod',
    ),
    origin(
      name='go-mod-226.mod',
      sha256='d082980903586906152f5792c22bcee210f0f2570e29e8eda8418fd2e8e861e7',
      url='https://proxy.golang.org/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/@v/v0.70.0.mod',
    ),
    origin(
      name='go-mod-227.mod',
      sha256='1066ff9ecc445bab0cd0857b9aa749f136e8ba3d6918eb08f974a1bf3f8103bc',
      url='https://proxy.golang.org/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/@v/v0.70.0.mod',
    ),
    origin(
      name='go-mod-228.mod',
      sha256='11a2e49dee71689b665e29148de1ad870d35a9c5e39c490f61ff98e9988ed616',
      url='https://proxy.golang.org/go.opentelemetry.io/otel/@v/v1.47.0.mod',
    ),
    origin(
      name='go-mod-229.mod',
      sha256='5b5184d8361c106394eff6abc967f4933721f040867a2a07c406788ca391d724',
      url='https://proxy.golang.org/go.opentelemetry.io/otel/log/@v/v1.47.0.mod',
    ),
    origin(
      name='go-mod-230.mod',
      sha256='95052b27898fbc50440e3fdf2a60a822063b396ddf65f6c12af4e8c3979d7280',
      url='https://proxy.golang.org/go.opentelemetry.io/otel/metric/@v/v1.47.0.mod',
    ),
    origin(
      name='go-mod-231.mod',
      sha256='bb66e8bdb0dbddb4a97c8a46224c2c8a9e74db74b2a2a4731b47aeb672494ab6',
      url='https://proxy.golang.org/go.opentelemetry.io/otel/sdk/@v/v1.47.0.mod',
    ),
    origin(
      name='go-mod-232.mod',
      sha256='94e81cb346847b1acad47dcecb54795c736d69e69f09346574ab4e7154c98ce6',
      url='https://proxy.golang.org/go.opentelemetry.io/otel/sdk/metric/@v/v1.47.0.mod',
    ),
    origin(
      name='go-mod-233.mod',
      sha256='ca9d8fff9fcde94b0a83aed11ddc87632ab4fcc75d2d5faca0178c286933d6cd',
      url='https://proxy.golang.org/go.opentelemetry.io/otel/trace/@v/v1.47.0.mod',
    ),
    origin(
      name='go-mod-234.mod',
      sha256='4bf9de8891d4d71507d92568022f8241fb828d8d0a6c9204c130bf030f3e3b2f',
      url='https://proxy.golang.org/go.yaml.in/yaml/v3/@v/v3.0.5.mod',
    ),
    origin(
      name='go-mod-235.zip',
      sha256='f2d70caa35f66283aec58b889af8c5f07c374c5934be27a738c1215263e19205',
      url='https://proxy.golang.org/go.yaml.in/yaml/v3/@v/v3.0.5.zip',
    ),
    origin(
      name='go-mod-236.mod',
      sha256='f9b8206155379c41362fecd719b0ef242de7b9c1dc700e621c72b231547c6e72',
      url='https://proxy.golang.org/golang.org/x/crypto/@v/v0.56.0.mod',
    ),
    origin(
      name='go-mod-237.zip',
      sha256='fdffb67dc8c0ecea55664eb42c323c2e3b5af9fa72cd120939106c2cdc11dcb4',
      url='https://proxy.golang.org/golang.org/x/crypto/@v/v0.56.0.zip',
    ),
    origin(
      name='go-mod-238.mod',
      sha256='7527ef545bf4e1ec8e38b4afddcc46480d75d3c2ae38a80cff1831d3152fabfe',
      url='https://proxy.golang.org/golang.org/x/net/@v/v0.58.0.mod',
    ),
    origin(
      name='go-mod-239.zip',
      sha256='aa78bbf8d55db3e6995630165e2bcd7dce6d0b8831c166fa03b80ac94fb650e7',
      url='https://proxy.golang.org/golang.org/x/net/@v/v0.58.0.zip',
    ),
    origin(
      name='go-mod-240.mod',
      sha256='90ff0f4a036bc1c24e6c006fe18d97d6d11683431f8f197b7ad48a341da72682',
      url='https://proxy.golang.org/golang.org/x/oauth2/@v/v0.36.0.mod',
    ),
    origin(
      name='go-mod-241.mod',
      sha256='febf4fed5dc12c0de24528f7065bf071cc74a2424070194aaf24617b91066cda',
      url='https://proxy.golang.org/golang.org/x/sync/@v/v0.24.0.mod',
    ),
    origin(
      name='go-mod-242.mod',
      sha256='9522f4c9806d1c26586ea80fa56292929bd295865e71981927f52996c6b1c831',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.49.0.mod',
    ),
    origin(
      name='go-mod-243.zip',
      sha256='e73a06591ca0d7016ce3ccb45c36a8ed7128468aecc1a357f94d815c760c6b31',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.49.0.zip',
    ),
    origin(
      name='go-mod-244.mod',
      sha256='cfc437810b8822bf57ca3ea4e39ebd418dd5671d72f2b110ce5a3164fa541b0b',
      url='https://proxy.golang.org/golang.org/x/term/@v/v0.47.0.mod',
    ),
    origin(
      name='go-mod-245.zip',
      sha256='d990d5ab94dfa41ba980645b721bba7490064337a01bb03e6cacace70e8df0bf',
      url='https://proxy.golang.org/golang.org/x/term/@v/v0.47.0.zip',
    ),
    origin(
      name='go-mod-246.mod',
      sha256='63270b8ca6290a720212e1d6e58b8d12a8aa315a1cb960411d7ec2998c0aab59',
      url='https://proxy.golang.org/golang.org/x/text/@v/v0.43.0.mod',
    ),
    origin(
      name='go-mod-247.zip',
      sha256='b75131f628f6e2e4892fd638d33127e952a5027775e0162b94ba069cb4e13863',
      url='https://proxy.golang.org/golang.org/x/text/@v/v0.43.0.zip',
    ),
    origin(
      name='go-mod-248.mod',
      sha256='6149b2491c92f67545fc5da0083a791e369b3f99670d30f52bde0604c48c9e69',
      url='https://proxy.golang.org/golang.org/x/time/@v/v0.15.0.mod',
    ),
    origin(
      name='go-mod-249.mod',
      sha256='484cd2303b3120a04be422d68d3081d1a92f26b5917568efe33729274fdf3178',
      url='https://proxy.golang.org/google.golang.org/api/@v/v0.293.0.mod',
    ),
    origin(
      name='go-mod-250.mod',
      sha256='62439ce5ffc349688dc89f06a683ef6458ef2fb29ab4a78b91f2b76a067abc39',
      url='https://proxy.golang.org/google.golang.org/genproto/@v/v0.0.0-20260724162435-b2f20204f0df.mod',
    ),
    origin(
      name='go-mod-251.zip',
      sha256='7faf3aec0f7140a35e9ff94aff351a7b1212d155d31752faba5eddf3c4a31e59',
      url='https://proxy.golang.org/google.golang.org/genproto/@v/v0.0.0-20260724162435-b2f20204f0df.zip',
    ),
    origin(
      name='go-mod-252.mod',
      sha256='67054845bb9b11d7915bb3278fbe451ac71bf624f7d345eaf25577654649825c',
      url='https://proxy.golang.org/google.golang.org/genproto/googleapis/api/@v/v0.0.0-20260724162435-b2f20204f0df.mod',
    ),
    origin(
      name='go-mod-253.mod',
      sha256='cc87a436b5812cd113ef688ec9252354ecd570f2f58095ad3d1d45e0a4a15f1a',
      url='https://proxy.golang.org/google.golang.org/genproto/googleapis/rpc/@v/v0.0.0-20261019180522-ce908d29299b.mod',
    ),
    origin(
      name='go-mod-254.zip',
      sha256='ebb3873bd63f34cf4d2af26f50bb671546c8ea2aff6ced0f4661c2d7e50c2719',
      url='https://proxy.golang.org/google.golang.org/genproto/googleapis/rpc/@v/v0.0.0-20261019180522-ce908d29299b.zip',
    ),
    origin(
      name='go-mod-255.mod',
      sha256='69aa2c57344f551512cc2e3d0d9eac8ca364334963f952ca4fb152e07239b1c4',
      url='https://proxy.golang.org/google.golang.org/grpc/@v/v1.84.0.mod',
    ),
    origin(
      name='go-mod-256.zip',
      sha256='a14bebefbac1ec115d9e1f8042006c185d65adf43a91644f3e58df0688831b95',
      url='https://proxy.golang.org/google.golang.org/grpc/@v/v1.84.0.zip',
    ),
    origin(
      name='go-mod-257.mod',
      sha256='a75c105a852fbd8da8d8cfac09c2eab9a206cfd27ed37c973737e23f632ca96e',
      url='https://proxy.golang.org/google.golang.org/protobuf/@v/v1.36.12.mod',
    ),
    origin(
      name='go-mod-258.zip',
      sha256='68f8a3174aff42950fd9bd02c11b45c6986eb8060508d124d1c3dd6bf86b9be6',
      url='https://proxy.golang.org/google.golang.org/protobuf/@v/v1.36.12.zip',
    ),
    origin(
      name='go-mod-259.mod',
      sha256='cce6c236be750d350cb9126c5b4c4dfe039945fde031eaf83601923bf117bebc',
      url='https://proxy.golang.org/gopkg.in/warnings.v0/@v/v0.1.2.mod',
    ),
    origin(
      name='go-mod-260.zip',
      sha256='c412b1f704c1e8ba59b6cfdb1072f8be847c03f77d6507c692913d6d9454e51c',
      url='https://proxy.golang.org/gopkg.in/warnings.v0/@v/v0.1.2.zip',
    ),
    origin(
      name='go-mod-261.mod',
      sha256='21579860a20306fcf43b1bd234d1fba319499c77611b71c05f9bf3ba90dab939',
      url='https://proxy.golang.org/gopkg.in/yaml.v3/@v/v3.0.1.mod',
    ),
    origin(
      name='go-mod-262.zip',
      sha256='aab8fbc4e6300ea08e6afe1caea18a21c90c79f489f52c53e2f20431f1a9a015',
      url='https://proxy.golang.org/gopkg.in/yaml.v3/@v/v3.0.1.zip',
    ),
    origin(
      name='go-mod-263.mod',
      sha256='723153f563c533701ad3991028dfeb21f679e08da7928c24ee14cb242e4e72b3',
      url='https://proxy.golang.org/mvdan.cc/sh/moreinterp/@v/v0.0.0-20260817215856-d6550df7ed8d.mod',
    ),
    origin(
      name='go-mod-264.mod',
      sha256='9e7707a2b4222f523ca703dd9c15369a960be46687782614147ae955a9c794e7',
      url='https://proxy.golang.org/mvdan.cc/sh/v3/@v/v3.13.2-0.20260817215856-d6550df7ed8d.mod',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Go module proxy for Arduino CLI',
  home_page='https://github.com/arduino/arduino-cli',
  license='GPL-3.0-only OR Apache-2.0',
)
