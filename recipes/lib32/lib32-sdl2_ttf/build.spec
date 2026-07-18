---
name: lib32-sdl2_ttf
version: 3.2.2
src: https://github.com/libsdl-org/SDL_ttf/releases/download/release-{version}/SDL2_ttf-{version}.tar.gz
depends: [lib32-sdl2, lib32-freetype2]
---
# Get Package

# Build
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"
export CC="gcc -m32" CXX="g++ -m32"

autoreconf -fiv

./configure --prefix=/usr --disable-static --disable-freetype-builtin --disable-harfbuzz-builtin --host=i686-linux-gnu --libdir=/usr/lib32

make 

# Install

mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
