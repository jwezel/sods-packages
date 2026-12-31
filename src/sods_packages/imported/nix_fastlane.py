# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_CFPropertyList import nix_CFPropertyList
from sods_packages.imported.nix_addressable import nix_addressable
from sods_packages.imported.nix_artifactory import nix_artifactory
from sods_packages.imported.nix_aws_sdk_s3 import nix_aws_sdk_s3
from sods_packages.imported.nix_babosa import nix_babosa
from sods_packages.imported.nix_colored_1_2 import nix_colored_1_2
from sods_packages.imported.nix_commander import nix_commander
from sods_packages.imported.nix_dotenv_2_8_1 import nix_dotenv_2_8_1
from sods_packages.imported.nix_emoji_regex import nix_emoji_regex
from sods_packages.imported.nix_excon import nix_excon
from sods_packages.imported.nix_faraday_1_10_4 import nix_faraday_1_10_4
from sods_packages.imported.nix_faraday_cookie_jar import nix_faraday_cookie_jar
from sods_packages.imported.nix_faraday_middleware import nix_faraday_middleware
from sods_packages.imported.nix_fastimage import nix_fastimage
from sods_packages.imported.nix_fastlane_sirp import nix_fastlane_sirp
from sods_packages.imported.nix_gh_inspector import nix_gh_inspector
from sods_packages.imported.nix_google_apis_androidpublisher_v3 import nix_google_apis_androidpublisher_v3
from sods_packages.imported.nix_google_apis_playcustomapp_v1 import nix_google_apis_playcustomapp_v1
from sods_packages.imported.nix_google_cloud_env import nix_google_cloud_env
from sods_packages.imported.nix_google_cloud_storage_1_47_0 import nix_google_cloud_storage_1_47_0
from sods_packages.imported.nix_highline import nix_highline
from sods_packages.imported.nix_http_cookie import nix_http_cookie
from sods_packages.imported.nix_json_2_21_1 import nix_json_2_21_1
from sods_packages.imported.nix_jwt_2_10_1 import nix_jwt_2_10_1
from sods_packages.imported.nix_mini_magick import nix_mini_magick
from sods_packages.imported.nix_multipart_post import nix_multipart_post
from sods_packages.imported.nix_naturally import nix_naturally
from sods_packages.imported.nix_optparse import nix_optparse
from sods_packages.imported.nix_plist import nix_plist
from sods_packages.imported.nix_ruby import nix_ruby
from sods_packages.imported.nix_rubyzip import nix_rubyzip
from sods_packages.imported.nix_security import nix_security
from sods_packages.imported.nix_simctl import nix_simctl
from sods_packages.imported.nix_terminal_notifier import nix_terminal_notifier
from sods_packages.imported.nix_terminal_table import nix_terminal_table
from sods_packages.imported.nix_tty_screen import nix_tty_screen
from sods_packages.imported.nix_tty_spinner import nix_tty_spinner
from sods_packages.imported.nix_word_wrap_ruby import nix_word_wrap_ruby
from sods_packages.imported.nix_xcodeproj import nix_xcodeproj
from sods_packages.imported.nix_xcpretty import nix_xcpretty
from sods_packages.imported.nix_xcpretty_travis_formatter import nix_xcpretty_travis_formatter

nix_fastlane = package(
  name='fastlane',
  version='2.227.2',
  source=origin(
    name='fastlane-2.227.2.gem',
    sha256='1dw9smmpzhlca2zzp2pgmr2slhwnz8926s5rnjfjrclilz33p22z',
    url='https://rubygems.org/downloads/fastlane-2.227.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_CFPropertyList,
    nix_addressable,
    nix_artifactory,
    nix_aws_sdk_s3,
    nix_babosa,
    nix_colored_1_2,
    nix_commander,
    nix_dotenv_2_8_1,
    nix_emoji_regex,
    nix_excon,
    nix_faraday_1_10_4,
    nix_faraday_cookie_jar,
    nix_faraday_middleware,
    nix_fastimage,
    nix_fastlane_sirp,
    nix_gh_inspector,
    nix_google_apis_androidpublisher_v3,
    nix_google_apis_playcustomapp_v1,
    nix_google_cloud_env,
    nix_google_cloud_storage_1_47_0,
    nix_highline,
    nix_http_cookie,
    nix_json_2_21_1,
    nix_jwt_2_10_1,
    nix_mini_magick,
    nix_multipart_post,
    nix_naturally,
    nix_optparse,
    nix_plist,
    nix_ruby,
    nix_rubyzip,
    nix_security,
    nix_simctl,
    nix_terminal_notifier,
    nix_terminal_table,
    nix_tty_screen,
    nix_tty_spinner,
    nix_word_wrap_ruby,
    nix_xcodeproj,
    nix_xcpretty,
    nix_xcpretty_travis_formatter,
  ),
  impure_host_toolchain=True,
  synopsis='The easiest way to automate beta deployments and releases for your iOS and Android apps',
  home_page='https://fastlane.tools',
  license='MIT',
)
