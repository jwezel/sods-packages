# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_dbip_country_lite import nix_dbip_country_lite
from sods_packages.imported.nix_go_toolchain_hover import nix_go_toolchain_hover
from sods_packages.imported.nix_sing_geoip_go_modules import (
  nix_sing_geoip_go_modules,
)

# Nixpkgs replaces the generator's main() with a rule-set writer fed with the
# dbip-country-lite database instead of GitHub releases.
_BUILD = Shell(
  Text(
    r'''set -eu
input_path() {
  printf '%s\n' "$SODS_INPUTS" | sed -n "s/^$1=//p" | head -n 1
}
GO=$(input_path go-toolchain-hover)
GO_MODULES=$(input_path sing-geoip-go-modules)
DBIP=$(input_path dbip-country-lite)
export GOROOT="$GO"
export PATH="$GO/bin:$PATH"
export GOPROXY="file://$GO_MODULES"
export GOSUMDB=off
export GOTOOLCHAIN=local
export GOFLAGS="-mod=mod -trimpath"
export CGO_ENABLED=0
export GOPATH="$PWD/.gopath"
export GOMODCACHE="$PWD/.gomodcache"
export GOCACHE="$PWD/.gocache"
export HOME="$PWD"
sed -i -e '/func main()/,/^}/d' main.go
cat >> main.go <<'EOF_MAIN'
func main() {
	var err error

	input := os.Args[1]
	ruleSetOutput := "rule-set"

	binary, err := os.ReadFile(input)
	if err != nil {
		panic(err)
	}
	_, countryMap, err := parse(binary)
	if err != nil {
		panic(err)
	}

	err = os.MkdirAll(ruleSetOutput, 0o755)
	if err != nil {
		panic(err)
	}
	for countryCode, ipNets := range countryMap {
		var headlessRule option.DefaultHeadlessRule
		headlessRule.IPCIDR = make([]string, 0, len(ipNets))
		for _, cidr := range ipNets {
			headlessRule.IPCIDR = append(headlessRule.IPCIDR, cidr.String())
		}
		var plainRuleSet option.PlainRuleSet
		plainRuleSet.Rules = []option.HeadlessRule{
			{
				Type:           C.RuleTypeDefault,
				DefaultOptions: headlessRule,
			},
		}
		srsPath, _ := filepath.Abs(filepath.Join(ruleSetOutput, "geoip-"+countryCode+".srs"))
		os.Stderr.WriteString("write " + srsPath + "\n")
		outputRuleSet, err := os.Create(srsPath)
		if err != nil {
			panic(err)
		}
		err = srs.Write(outputRuleSet, plainRuleSet)
		if err != nil {
			outputRuleSet.Close()
			panic(err)
		}
		outputRuleSet.Close()
	}
}
EOF_MAIN
go build -o sing-geoip .
./sing-geoip "$DBIP/share/dbip/dbip-country-lite.mmdb"'''
  )
)

_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/share/sing-box/rule-set"
cp rule-set/* "$out/share/sing-box/rule-set/"
chmod 644 "$out/share/sing-box/rule-set/"*'''
  )
)

nix_sing_geoip = package(
  name='sing-geoip',
  version='2026-12',
  source=origin(
    name='source',
    sha256='sha256-nIrbiECK25GyuPEFqMvPdZUShC2JC1NI60Y10SsoWyY=',
    url='https://github.com/SagerNet/sing-geoip/archive/refs/tags/20240312.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('build', (_BUILD,)),
    Phase('install', (_INSTALL,)),
  ),
  inputs=(
    nix_dbip_country_lite,
    nix_go_toolchain_hover,
    nix_sing_geoip_go_modules,
  ),
  impure_host_toolchain=True,
  synopsis='GeoIP data for sing-box',
  home_page='https://github.com/SagerNet/sing-geoip',
  license='CC-BY-4.0',
)
