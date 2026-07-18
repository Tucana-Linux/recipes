---
name: lib32-nettle
version: 4.0
src: https://gnu.mirror.constant.com/nettle/nettle-{version}.tar.gz
depends: [nettle, lib32-glibc]
---
# Get Package
export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

# Build

./configure --prefix=/usr --disable-static  --libdir=/usr/lib32

make 

# Install

mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
