---
name: lib32-fribidi
version: 1.0.16
src: https://github.com/fribidi/fribidi/releases/download/v{version}/fribidi-{version}.tar.xz
depends: [fribidi, lib32-glibc]
---
# Get Package

export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

# Build

mkdir build
cd build

meson --prefix=/usr --buildtype=release --libdir=/usr/lib32 ..

ninja

# Install
mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
