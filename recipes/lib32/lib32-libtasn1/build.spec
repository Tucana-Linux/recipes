---
name: lib32-libtasn1
version: 4.21.0
src: https://gnu.mirror.constant.com/libtasn1/libtasn1-{version}.tar.gz
depends: [libtasn1, lib32-glibc]
---
export CFLAGS+="-m32"
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

# Get Package

# Build

./configure --prefix=/usr --disable-static --libdir=/usr/lib32

make 

# Install

mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
