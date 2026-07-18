---
name: criu
version: 4.2
src: http://github.com/checkpoint-restore/criu/archive/v{version}/criu-{version}.tar.gz
depends: [python-protobuf, libbsd, libgcc, gnutls, libbpf, libdrm, libnet, libnl, nftables, protobuf-c, python, util-linux]
make_depends: [protobuf-c, asciidoc, git, python-build, python-installer, setuptools, wheel, xmlto]
---
# Get Package

# Build

# shellcheck disable=SC2001 -- archlinux
make V=1 criu crit lib amdgpu_plugin docs
python3 -m build --wheel --no-isolation --skip-dependency-check crit
python3 -m build --wheel --no-isolation --skip-dependency-check lib

# Install
sed -e "s,--upgrade --ignore-installed,--no-index --no-deps -v --no-build-isolation,g" -i lib/Makefile -i crit/Makefile
make V=1 \
  DESTDIR=$PKG_DIR \
  PREFIX=/usr \
  SBINDIR=/usr/bin \
  LIBDIR=/usr/lib \
  LIBEXECDIR=/usr/lib \
  PIPFLAGS="--no-build-isolation --no-index --no-deps --progress-bar off --upgrade --ignore-installed" \
  install-criu install-lib install-amdgpu_plugin install-cuda_plugin install-crit install-man
# suppress warning
rm -rf "$PKG_DIR/usr/include/compel/common/asm"
