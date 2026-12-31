# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_google_apis_core import nix_google_apis_core
from sods_packages.imported.nix_ruby import nix_ruby

nix_google_apis_androidpublisher_v3 = package(
  name='google-apis-androidpublisher_v3',
  version='0.54.0',
  source=origin(
    name='google-apis-androidpublisher_v3-0.54.0.gem',
    sha256='046j100lrh5dhb8p3gr38fyqrw8vcif97pqb55ysipy874lafw49',
    url='https://rubygems.org/downloads/google-apis-androidpublisher_v3-0.54.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_google_apis_core,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='This is the simple REST client for Google Play Android Developer API V3. Simple REST clients are Ruby client libraries that provide access to Google services via their HTTP REST API endpoints. These libraries are generated and updated automatically based on the discovery documents published by the service, and they handle most concerns such as authentication, pagination, retry, timeouts, and logging. You can use this client to access the Google Play Android Developer API, but note that some services may provide a separate modern client that is easier to use.',
  home_page='https://github.com/google/google-api-ruby-client',
  license='Apache-2.0',
)
