---
name: lib32-freetype2
version: 2.14.3
src: https://downloads.sourceforge.net/freetype/freetype-{version}.tar.xz
depends: [lib32-harfbuzz, lib32-libpng, freetype2]
---
# Get Package

# Build
export CFLAGS+="-m32"
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

sed -ri "s:.*(AUX_MODULES.*valid):\1:" modules.cfg &&

sed -r "s:.*(#.*SUBPIXEL_RENDERING) .*:\1:" \
    -i include/freetype/config/ftoption.h 
./configure --prefix=/usr --enable-freetype-config --disable-static --libdir=/usr/lib32

make 

# Install
mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
