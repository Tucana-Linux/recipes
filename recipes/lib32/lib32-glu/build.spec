---
name: lib32-glu
version: 9.0.3
src: https://archive.mesa3d.org//glu/glu-{version}.tar.xz
depends: [lib32-mesa, glu]
---
# Get Package

# Build

export CFLAGS+="-m32"
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

mkdir build
cd build

meson --prefix=/usr -Dgl_provider=gl --buildtype=release  --libdir=/usr/lib32 .. 

ninja

# Install

mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
