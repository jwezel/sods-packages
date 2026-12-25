# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs defines empty-pdf with a source-less derivation that runs
# ImageMagick during the build phase to emit a blank Letter-sized PDF.  SODS
# outputs are directory trees, so write a valid blank one-page PDF directly
# instead of pulling in the ImageMagick dependency chain.
_INSTALL = Shell(
  Text('''mkdir -p "$out"
cat > "$out/empty.pdf" <<'SODS_PDF'
%PDF-1.4
1 0 obj
<< /Type /Catalog /Pages 2 0 R >>
endobj
2 0 obj
<< /Type /Pages /Kids [3 0 R] /Count 1 >>
endobj
3 0 obj
<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] >>
endobj
xref
0 4
0000000000 65535 f 
0000000009 00000 n 
0000000058 00000 n 
0000000115 00000 n 
trailer
<< /Size 4 /Root 1 0 R >>
startxref
186
%%EOF
SODS_PDF''')
)

nix_empty_pdf = package(
  name='empty-pdf',
  version='0',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='Empty PDF file intended for testing',
  home_page='https://github.com/NixOS/nixpkgs',
)
