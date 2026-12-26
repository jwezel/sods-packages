# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Coq 8.18 and the Jupyter kernel need Python 3.12, Coq and OCaml
# runtime libraries.  Nixpkgs builds all of them from source; Ubuntu
# 24.04 provides matching .debs, so bundle them as one dependency
# package.
_INSTALL = Shell(
  Text(
    r'''set -eu
root="$TMPDIR/root"
mkdir -p "$root" "$out"
list="$TMPDIR/sources.list"
printf '%s\n' "${SODS_SOURCES:-}" > "$list"
xargs -P "${SODS_JOBS:-4}" -I{} sh -c 'path=${1#*=}; dpkg-deb -x "$path" "$2"' sh {} "$root" < "$list"
if [ ! -x "$root/usr/bin/coqidetop.opt" ] || [ ! -x "$root/usr/bin/python3.12" ]; then
  echo 'coq-jupyter-deps: missing bundled interpreter or coqidetop' >&2
  exit 1
fi
cp -a "$root/usr/." "$out/"
chmod -R u+w "$out"
find "$out" -xtype l -delete
mkdir -p "$out/etc"
cat > "$out/etc/ocamlfind.conf" <<EOF
destdir="$out/lib/ocaml"
path="$out/lib/ocaml:$out/lib/ocaml/METAS"
EOF
rm -rf "$root"
'''
  )
)

_SOURCES = (
  ('cdebconf', '1qjcd12kgablyv3fr6f0pz11zb76qyasrjjbhyi03gv2dbswf4h9', 'https://archive.ubuntu.com/ubuntu/pool/main/c/cdebconf/cdebconf_0.271ubuntu3_amd64.deb'),
  ('coq', '0fsdwmvkbinc95m1nrnlnhd0z55c576xbvaydwkk12axlwbpm292', 'https://archive.ubuntu.com/ubuntu/pool/universe/c/coq/coq_8.18.0+dfsg-1build2_amd64.deb'),
  ('gdb', '0iapv3rsyjx9211j1chd7d05r3snkis0frlf9530cddwwcyc4sbh', 'https://archive.ubuntu.com/ubuntu/pool/main/g/gdb/gdb_15.1-1ubuntu1~24.04.1_amd64.deb'),
  ('libbabeltrace1', '1py2q2lhswi7g0nbaacmaz75ns9hv3j5i1271nsxf5c1wvxvkw1h', 'https://archive.ubuntu.com/ubuntu/pool/main/b/babeltrace/libbabeltrace1_1.5.11-3build3_amd64.deb'),
  ('libbz2-1.0', '0shj91ndh04473ivv419wfscjwrdgldqh0nf5y5h3r8y1fq0ivin', 'https://archive.ubuntu.com/ubuntu/pool/main/b/bzip2/libbz2-1.0_1.0.8-5.1ubuntu0.1_amd64.deb'),
  ('libcoq-core-ocaml', '1a8j3kvmfiv0sxg3fcpmqqkvq3rclfwy0xca1y8y83djknrqyz02', 'https://archive.ubuntu.com/ubuntu/pool/universe/c/coq/libcoq-core-ocaml_8.18.0+dfsg-1build2_amd64.deb'),
  ('libcoq-stdlib', '08sbc6xl2qh4z9313xqmlww818mvypp62jllj7lvawccmyrrn4xg', 'https://archive.ubuntu.com/ubuntu/pool/universe/c/coq/libcoq-stdlib_8.18.0+dfsg-1build2_amd64.deb'),
  ('libcrypt1', '0cjqmjlc0wr300r5hvybvilia4dv3n8c61f3z0mm367ksrf7hx4l', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxcrypt/libcrypt1_4.4.36-4build1_amd64.deb'),
  ('libdb5.3t64', '07hn2d50x0vhg2j2lwsp3sz7jmb8snjpsabbpjvx1zfqzb42b2m7', 'https://archive.ubuntu.com/ubuntu/pool/main/d/db5.3/libdb5.3t64_5.3.28%2bdfsg2-7_amd64.deb'),
  ('libdebian-installer4', '0pz27kbjpi1hxjhh037zcawkwi73k4dm1xxazvn1fsmwlvpc4x6h', 'https://archive.ubuntu.com/ubuntu/pool/main/libd/libdebian-installer/libdebian-installer4_0.124ubuntu2_amd64.deb'),
  ('libdebuginfod-common', '0m24a3m26d3pjbs1pzh4rlacialja811f4znanadkf23pz5hkbbn', 'https://archive.ubuntu.com/ubuntu/pool/main/e/elfutils/libdebuginfod-common_0.190-1.1ubuntu0.2_all.deb'),
  ('libdebuginfod1t64', '1m1zra3mlcamr5dmp361r9dmhxgfkj6av0asi1smpwakmhqgf9c4', 'https://archive.ubuntu.com/ubuntu/pool/main/e/elfutils/libdebuginfod1t64_0.190-1.1ubuntu0.2_amd64.deb'),
  ('libexpat1', '0hm9dig0nj8rv3gmiygjs2f0z50wg2pfbnvjlj0y6ij0a25wnng0', 'https://archive.ubuntu.com/ubuntu/pool/main/e/expat/libexpat1_2.6.1-2ubuntu0.10_amd64.deb'),
  ('libffi8', '18iqy2svv1yaqv8skpj3903ajvjfsb8fzx2138rws26y8ivnlzk3', 'https://archive.ubuntu.com/ubuntu/pool/main/libf/libffi/libffi8_3.4.6-1build1_amd64.deb'),
  ('libfindlib-ocaml', '0h36nz0pswp4h431zd3v1x20gjzf0yghvpfkypf9vif83ykzabf2', 'https://archive.ubuntu.com/ubuntu/pool/universe/f/findlib/libfindlib-ocaml_1.9.6-1build4_amd64.deb'),
  ('libgmp10', '1z6q1dq1i7pb6gvixidalndafmmfpgm6kwf4p7hs22jgyzjmx6k4', 'https://archive.ubuntu.com/ubuntu/pool/main/g/gmp/libgmp10_6.3.0+dfsg-2ubuntu6_amd64.deb'),
  ('libipt2', '1589c22gjlbn1m5bpgmnkdf23l5vx7q9zkg2k6h1qk2rkmqh4iy1', 'https://archive.ubuntu.com/ubuntu/pool/main/i/intel-processor-trace/libipt2_2.0.6-1build1_amd64.deb'),
  ('liblzma5', '0rr1wl5bv6nmx08410195xmlrib15kl33a227wfy4cck6fi5vksv', 'https://archive.ubuntu.com/ubuntu/pool/main/x/xz-utils/liblzma5_5.6.1%2breally5.4.5-1ubuntu0.4_amd64.deb'),
  ('libncursesw6', '0s691zgd0jal9g7xj5ad65l6yxv85zywm034yrqds7axfn49972p', 'https://archive.ubuntu.com/ubuntu/pool/main/n/ncurses/libncursesw6_6.4%2b20240113-1ubuntu2.2_amd64.deb'),
  ('libnorm1t64', '1iicb033sx8rlj0dq60g3kp488v5m2c2z4iqyfsx3wncwix09whg', 'https://archive.ubuntu.com/ubuntu/pool/universe/n/norm/libnorm1t64_1.5.9+dfsg-3.1build1_amd64.deb'),
  ('libpgm-5.3-0t64', '19fh8p2y22yiyq48v34jwn9mcfi022fpjhgm6kdb61x2crc650lk', 'https://archive.ubuntu.com/ubuntu/pool/universe/libp/libpgm/libpgm-5.3-0t64_5.3.128~dfsg-2.1build1_amd64.deb'),
  ('libpython3.12-minimal', '0bqa9c3b4swjvlsx96l5wfa844y57k2gbcn0aswsdhybz07wdnzj', 'https://archive.ubuntu.com/ubuntu/pool/main/p/python3.12/libpython3.12-minimal_3.12.3-1ubuntu0.19_amd64.deb'),
  ('libpython3.12-stdlib', '1x2qi6ba8gw1x2hlsbn8wrwg0wapf53sr8wz19zkdh78ja3blnhc', 'https://archive.ubuntu.com/ubuntu/pool/main/p/python3.12/libpython3.12-stdlib_3.12.3-1ubuntu0.19_amd64.deb'),
  ('libpython3.12t64', '1n7bpdh8n1fhqcbr10bfd35ph5ppsg6fh7ly5bq4s02n71sgag16', 'https://archive.ubuntu.com/ubuntu/pool/main/p/python3.12/libpython3.12t64_3.12.3-1ubuntu0.19_amd64.deb'),
  ('libreadline8t64', '1r8r64335sh0wb4va5n6ziwn9s160jd1xk1ra8gn2fzhdnhpffan', 'https://archive.ubuntu.com/ubuntu/pool/main/r/readline/libreadline8t64_8.2-4build1_amd64.deb'),
  ('libsodium23', '0dp27s68xf6jxa4fg72frla1qz5mbzpkn8plyjv72zszsvxzimkl', 'https://archive.ubuntu.com/ubuntu/pool/main/libs/libsodium/libsodium23_1.0.18-1ubuntu0.24.04.1_amd64.deb'),
  ('libsource-highlight-common', '19b04in8zhw9yhb17crf50gqlzlc3ansqmigyhrzzp5a1hwiwcrz', 'https://archive.ubuntu.com/ubuntu/pool/main/s/source-highlight/libsource-highlight-common_3.1.9-4.3build1_all.deb'),
  ('libsource-highlight4t64', '0w4lhx9xn8cc4kmbpi9351kd6imc868kpayl58ng4sb6nzckbvz0', 'https://archive.ubuntu.com/ubuntu/pool/main/s/source-highlight/libsource-highlight4t64_3.1.9-4.3build1_amd64.deb'),
  ('libsqlite3-0', '194yxxdjgfcxbvrr4kypmz70dby5967iv35p8irz1rpd0imciy1p', 'https://archive.ubuntu.com/ubuntu/pool/main/s/sqlite3/libsqlite3-0_3.45.1-1ubuntu2.12_amd64.deb'),
  ('libssl3t64', '1fa941196dl6473s36d6v9bjq8gzlkvb07kqrv0kgd84d6443jf2', 'https://archive.ubuntu.com/ubuntu/pool/main/o/openssl/libssl3t64_3.0.13-0ubuntu3.18_amd64.deb'),
  ('libstdlib-ocaml', '11vj0bixhhk5lwdi6pmp4pdzs14szylmsz5l5fr1bcpqcrc0iz8c', 'https://archive.ubuntu.com/ubuntu/pool/universe/o/ocaml/libstdlib-ocaml_4.14.1-1ubuntu1_amd64.deb'),
  ('libtextwrap1', '1dp6fs2asra56x1ls7ga3g4c6pq21aixzzb1madawpdq524kl2hs', 'https://archive.ubuntu.com/ubuntu/pool/main/libt/libtextwrap/libtextwrap1_0.1-17build1_amd64.deb'),
  ('libtinfo6', '1n83zw4s81g33rz0c2iri9hi5yx3ns5j1gdyx9rx4qdbppr6symn', 'https://archive.ubuntu.com/ubuntu/pool/main/n/ncurses/libtinfo6_6.4%2b20240113-1ubuntu2.2_amd64.deb'),
  ('libzarith-ocaml', '0q9q2n8bvvzvymwljv7nfyiwnhgb0xpasxidzn8nk4b7al5rscdp', 'https://archive.ubuntu.com/ubuntu/pool/universe/o/ocaml-zarith/libzarith-ocaml_1.13-2build4_amd64.deb'),
  ('libzmq5', '00nlanfijnihkbdm6wvx6arp2ffrp9azsfpjzs1yrqv4l799gwgz', 'https://archive.ubuntu.com/ubuntu/pool/universe/z/zeromq3/libzmq5_4.3.5-1build2_amd64.deb'),
  ('ocaml-base', '1mrmvp8nk3qhpq62r22kg50ys5n41sk14lvv3aiprnw47kgwivsq', 'https://archive.ubuntu.com/ubuntu/pool/universe/o/ocaml/ocaml-base_4.14.1-1ubuntu1_amd64.deb'),
  ('ocaml-findlib', '121qyvzqxa0ssx8cz4ayr2nymb8vs222fqmvf4a88qcvv6l6b02m', 'https://archive.ubuntu.com/ubuntu/pool/universe/f/findlib/ocaml-findlib_1.9.6-1build4_amd64.deb'),
  ('python3-asttokens', '1x2848q09i4i8pkfdvkbbxrylgk5s6ffir2cizf3znypw0ljrimq', 'https://archive.ubuntu.com/ubuntu/pool/universe/p/python-asttokens/python3-asttokens_2.4.1-1_all.deb'),
  ('python3-bytecode', '0mh3jvdkj6iashidj8yccf2hnvsv717g706f55v06zj9rsgpan9h', 'https://archive.ubuntu.com/ubuntu/pool/universe/p/python-bytecode/python3-bytecode_0.15.1-3_all.deb'),
  ('python3-comm', '1iqx49fiwscv4nknxkga46g50zh844mdds0y651yi7ww3mnnsy8a', 'https://archive.ubuntu.com/ubuntu/pool/universe/j/jupyter-comm/python3-comm_0.2.1-1_all.deb'),
  ('python3-coverage', '02rprpz54vryb0lvxf46bqi6rqp67waq89yg2g30m2s20yq4p6i5', 'https://archive.ubuntu.com/ubuntu/pool/universe/p/python-coverage/python3-coverage_7.4.4+dfsg1-0ubuntu2_amd64.deb'),
  ('python3-dateutil', '0s3xa668kyxa4b6681f6hh1kbffpja5iqajmvrxdfym5idbldvnd', 'https://archive.ubuntu.com/ubuntu/pool/main/p/python-dateutil/python3-dateutil_2.8.2-3ubuntu1_all.deb'),
  ('python3-debugpy', '0kf69xlyjbijdl37f8ms2pdxnghbl54k5x44s3ifsnhrd4rrkayn', 'https://archive.ubuntu.com/ubuntu/pool/universe/d/debugpy/python3-debugpy_1.8.0+ds-4ubuntu4_all.deb'),
  ('python3-decorator', '1s27inb3dj3lsg6ym4s6655h5v4jbj873z6hgqdnizdjsz4ks1k0', 'https://archive.ubuntu.com/ubuntu/pool/main/p/python-decorator/python3-decorator_5.1.1-5_all.deb'),
  ('python3-entrypoints', '07qg6j9irkm2pbp1n7nn92whz1j19kl7h5qz7jmv6rflka3jqbx5', 'https://archive.ubuntu.com/ubuntu/pool/universe/e/entrypoints/python3-entrypoints_0.4-2_all.deb'),
  ('python3-exceptiongroup', '1kqadbvxsm55nbmm6d3rn9nwyggjgjrw4v14bm3g5jqgiq1zjpa8', 'https://archive.ubuntu.com/ubuntu/pool/universe/p/python-exceptiongroup/python3-exceptiongroup_1.2.0-1_all.deb'),
  ('python3-executing', '19z4pzklh3b3m0wvbhgx8v916snwmv7j5q063x87ml94vhak5gsp', 'https://archive.ubuntu.com/ubuntu/pool/universe/p/python-executing/python3-executing_2.0.1-0.1_all.deb'),
  ('python3-future', '07rsm8sb8x7ld0cs58mr891s0ij63pv0avzjjwglypjwg6vvyi09', 'https://archive.ubuntu.com/ubuntu/pool/universe/p/python-future/python3-future_0.18.2-6ubuntu2_all.deb'),
  ('python3-ipykernel', '1kshk6xvlcj5b78nnyig2y20p951j892i6jlb74fggc42270awfm', 'https://archive.ubuntu.com/ubuntu/pool/universe/i/ipykernel/python3-ipykernel_6.29.3-1_all.deb'),
  ('python3-ipython', '17859xca6rd22zx53hqyf7s467psp0g5jl8c35c6i36pavmwf4qv', 'https://archive.ubuntu.com/ubuntu/pool/universe/i/ipython/python3-ipython_8.20.0-1_all.deb'),
  ('python3-jedi', '0jzqvm37pnvw9vr1hpzvm3iq17dy7h2wj1867k3nqjb4x24949l5', 'https://archive.ubuntu.com/ubuntu/pool/universe/p/python-jedi/python3-jedi_0.19.1+ds1-1_all.deb'),
  ('python3-jupyter-client', '0hk4wjkxg45m3drypbal2lvhy9aapvzvmfkgnjdann69yp2slj1p', 'https://archive.ubuntu.com/ubuntu/pool/universe/j/jupyter-client/python3-jupyter-client_7.4.9-2ubuntu1_all.deb'),
  ('python3-jupyter-core', '199xzv98cak39940z52ij4pvb3fkngqzpb8v8vv43i96wwaq0hdd', 'https://archive.ubuntu.com/ubuntu/pool/universe/j/jupyter-core/python3-jupyter-core_5.3.2-1ubuntu1_all.deb'),
  ('python3-lib2to3', '0cfg8dzgwfsmm2s27pbpjnvcifi3a6ayc56iq0plvc4489rsxjq6', 'https://archive.ubuntu.com/ubuntu/pool/universe/p/python3-stdlib-extensions/python3-lib2to3_3.12.3-0ubuntu1_all.deb'),
  ('python3-matplotlib-inline', '1h1vqw1rnmbxx9s95mx6jsyn8pbnc0jslcb33djvsr06zzmlvjzg', 'https://archive.ubuntu.com/ubuntu/pool/universe/m/matplotlib-inline/python3-matplotlib-inline_0.1.6-2_all.deb'),
  ('python3-nest-asyncio', '182bffxspnlna55idm6d7kjccy3fj3f146hq3k4mc9vlf6f28kzg', 'https://archive.ubuntu.com/ubuntu/pool/universe/p/python-nest-asyncio/python3-nest-asyncio_1.5.4-1_all.deb'),
  ('python3-packaging', '1dkxi3zdfmi5wq31zggq1g2552g5ki2xis7rziwdxhhjjmp97k6y', 'https://archive.ubuntu.com/ubuntu/pool/main/p/python-packaging/python3-packaging_24.0-1_all.deb'),
  ('python3-parso', '02kl7hcm9bngcpc7dm0dggzwvss966maq95vjwy1hnivfsis03j4', 'https://archive.ubuntu.com/ubuntu/pool/universe/p/parso/python3-parso_0.8.3-1_all.deb'),
  ('python3-pexpect', '181bc4qym3j7n850bn799vmqg7wxgmi6lbkf3z13s9w7yk8ma6nd', 'https://archive.ubuntu.com/ubuntu/pool/main/p/pexpect/python3-pexpect_4.9-2_all.deb'),
  ('python3-platformdirs', '0kx9xdkdndzpiqp16dnnbyj1720xmjzbc1nz2g83nis5717f55c2', 'https://archive.ubuntu.com/ubuntu/pool/main/p/platformdirs/python3-platformdirs_4.2.0-1_all.deb'),
  ('python3-prompt-toolkit', '1nk5228s97hn5f27rsyv5wp1wc9hjzm1n05k0rbb834hnjyv3qr3', 'https://archive.ubuntu.com/ubuntu/pool/universe/p/prompt-toolkit/python3-prompt-toolkit_3.0.43-1_all.deb'),
  ('python3-psutil', '0my97wylblxb8ydynb7mn9jhbllifabpp0mpwdpirb89kbwxirav', 'https://archive.ubuntu.com/ubuntu/pool/main/p/python-psutil/python3-psutil_5.9.8-2build2_amd64.deb'),
  ('python3-ptyprocess', '181k4zcv90xzvpifwn9h45kyxch7ldzqhx8ks97pg0817dx053c8', 'https://archive.ubuntu.com/ubuntu/pool/main/p/ptyprocess/python3-ptyprocess_0.7.0-5_all.deb'),
  ('python3-pure-eval', '1dsf8h57z41n26s2x3gxzvjphxk8xic97j9l22g6r1bp76rnwx4z', 'https://archive.ubuntu.com/ubuntu/pool/universe/p/python-pure-eval/python3-pure-eval_0.2.2-1_all.deb'),
  ('python3-py', '0n7mxdxz037gdrny08mwzvpzhz05p4kaq85jmly170fzfzvdb7fz', 'https://archive.ubuntu.com/ubuntu/pool/universe/p/python-py/python3-py_1.11.0-2_all.deb'),
  ('python3-pydevd', '1a1l97kqsj59knx7j65mwszg65prgfrg2rbj9xcwv82zw1bm7nn4', 'https://archive.ubuntu.com/ubuntu/pool/universe/p/pydevd/python3-pydevd_2.10.0+ds-10ubuntu1_amd64.deb'),
  ('python3-pygments', '1l3ac7ykvx1vnw02ic3p03ms3y5zrqqrl7n77dadg77r467k0v62', 'https://archive.ubuntu.com/ubuntu/pool/main/p/pygments/python3-pygments_2.17.2%2bdfsg-1_all.deb'),
  ('python3-six', '1bm1lx20nhqgnphd920rvlql58ls3djg05mwysycrzl999ibprjl', 'https://archive.ubuntu.com/ubuntu/pool/main/s/six/python3-six_1.16.0-4_all.deb'),
  ('python3-stack-data', '1p1hl5f6dwrjc7nv7gp43xy3lp8zfk852v2kg4d099fdzf0x351w', 'https://archive.ubuntu.com/ubuntu/pool/universe/p/python-stack-data/python3-stack-data_0.6.3-1_all.deb'),
  ('python3-tornado', '0j9y2pwlxg992ghy3c5rl63yc31nnmyrxqqrcmm6r7052qw7l5fh', 'https://archive.ubuntu.com/ubuntu/pool/main/p/python-tornado/python3-tornado_6.4.0-1ubuntu0.8_amd64.deb'),
  ('python3-traitlets', '10mb7d50hrmr9s27jfil1h2759x0vph7g5p341rx3jkyfrlfxcpv', 'https://archive.ubuntu.com/ubuntu/pool/universe/t/traitlets/python3-traitlets_5.5.0-2_all.deb'),
  ('python3-typeshed', '1s5ybcx2p741idab8lnidr7bw42zjfkfbq4w18zmpk1zvy082307', 'https://archive.ubuntu.com/ubuntu/pool/universe/t/typeshed/python3-typeshed_0.0~git20231111.6764465-3_all.deb'),
  ('python3-typing-extensions', '12hfqisivpjxvs42dgphjjiib46b5rznvg8jkwdplspzg8ywx8ba', 'https://archive.ubuntu.com/ubuntu/pool/main/p/python-typing-extensions/python3-typing-extensions_4.10.0-1_all.deb'),
  ('python3-wcwidth', '0h7zi9b10r0p9aajz5pf3frbwwb3vi66nvpn24qka2cpi9iz6x8w', 'https://archive.ubuntu.com/ubuntu/pool/main/w/wcwidth/python3-wcwidth_0.2.5+dfsg1-1.1ubuntu1_all.deb'),
  ('python3-zmq', '0637d0pynivsn18ygk7yxgi4is60zm57n58r9k808rq1vnv9nxsf', 'https://archive.ubuntu.com/ubuntu/pool/universe/p/pyzmq/python3-zmq_24.0.1-5build1_amd64.deb'),
  ('python3.12', '1975c0q57hs407vwfq8xv85ih5cwr7c202c5q2pclnhqs4m9qjn2', 'https://archive.ubuntu.com/ubuntu/pool/main/p/python3.12/python3.12_3.12.3-1ubuntu0.19_amd64.deb'),
  ('python3.12-minimal', '1kcqah3ndmriaix2db5wkhmm8y9vr7lfqa2plprvpl6ix1ya78l8', 'https://archive.ubuntu.com/ubuntu/pool/main/p/python3.12/python3.12-minimal_3.12.3-1ubuntu0.19_amd64.deb'),
  ('zlib1g', '1yfxzda1g3ll69s2p9p3k4ig1f4crhc2695v3li6i58kvv44jqip', 'https://archive.ubuntu.com/ubuntu/pool/main/z/zlib/zlib1g_1.3.dfsg-3.1ubuntu2.3_amd64.deb'),
)

nix_coq_jupyter_deps = package(
  name='coq-jupyter-deps',
  version='8.18.0',
  sources=tuple(
    origin(name=name, sha256=sha256, url=url)
    for name, sha256, url in _SOURCES
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Ubuntu runtime for Coq and the Jupyter kernel',
  home_page='https://www.ubuntu.com/',
  license='GPL-3.0-or-later',
)
