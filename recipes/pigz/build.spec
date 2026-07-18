---
name: pigz
version: 2.8
src: https://www.zlib.net/pigz/pigz-{version}.tar.gz
depends: [zlib]
---
#ARCH_PKG=pigz
#ARCH_VAR=pkgver

# Get Package

# Build

make 

# Install

install -Dm755 pigz \
  $PKG_DIR/usr/bin/pigz

pushd $PKG_DIR/usr/bin
  ln -s pigz unpigz 
popd

install -Dm644 pigz.1 \
  $PKG_DIR/usr/share/man/man1/pigz.1
install -Dm644 README \
  $PKG_DIR/usr/share/licenses/$PACKAGE/README
