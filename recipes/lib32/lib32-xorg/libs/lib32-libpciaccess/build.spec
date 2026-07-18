---
name: lib32-libpciaccess
version: 0.19
src: https://www.x.org/pub/individual/lib/libpciaccess-{version}.tar.xz
depends: [lib32-zlib, libpciaccess]
---
export CFLAGS+="-m32"
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

# Build
mkdir -p build
cd build
meson setup --prefix=/usr --buildtype=release --libdir=/usr/lib32 .. 

ninja

# Install

mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
