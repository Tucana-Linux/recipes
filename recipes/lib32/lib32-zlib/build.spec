---
name: lib32-zlib
version: 1.3.2
src: https://zlib.net/zlib-{version}.tar.xz
depends: [lib32-glibc, zlib]
---
export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"

# Get Package

# Build

./configure --prefix=/usr  --libdir=/usr/lib32

make 

# Install
mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /

#Strip Binary
strip $PKG_DIR/usr/lib32/libz.so.$PKG_VER
