---
name: lib32-pixman
version: 0.46.4
src: https://www.cairographics.org/releases/pixman-{version}.tar.gz
depends: [lib32-glibc, pixman]
---
# Get Package

# Build

export CFLAGS+="-m32"
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

mkdir build
cd build

meson --prefix=/usr --buildtype=release --libdir=/usr/lib32

ninja

# Install

mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
