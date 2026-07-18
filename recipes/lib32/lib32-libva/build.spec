---
name: lib32-libva
version: 2.23.0
src: https://github.com/intel/libva/archive/{version}/libva-{version}.tar.gz
depends: [lib32-mesa, libva]
---
# Get Package

# Build
export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"
mkdir -p build
cd build
meson setup --prefix=/usr --libdir=/usr/lib32 ..

ninja

# Install

mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
