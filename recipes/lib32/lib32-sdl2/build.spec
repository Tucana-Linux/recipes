---
name: lib32-sdl2
version: 2.32.10
src: https://www.libsdl.org/release/SDL2-{version}.tar.gz
depends: [lib32-glibc, lib32-alsa-lib, sdl2]
---
# Get Package

# Build
export CC="gcc -m32"
export CXX="g++ -m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

./configure --prefix=/usr --libdir=/usr/lib32

make 

# Install

mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
rm -v $PKG_DIR/usr/lib32/libSDL2*.a
