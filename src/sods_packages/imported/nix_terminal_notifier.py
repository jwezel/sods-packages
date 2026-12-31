# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_terminal_notifier = package(
  name='terminal-notifier',
  version='2.0.0',
  source=origin(
    name='terminal-notifier-2.0.0.gem',
    sha256='1slc0y8pjpw30hy21v8ypafi8r7z9jlj4bjbgz03b65b28i2n3bs',
    url='https://rubygems.org/downloads/terminal-notifier-2.0.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='terminal-notifier is a command-line tool to send macOS User Notifications. This gem wraps the tool and ships the application bundle it needs, so that notifications can be posted from Ruby without any extra installation.',
  home_page='https://github.com/julienXX/terminal-notifier',
  license='MIT',
)
