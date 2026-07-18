---
name: lib32-intel-vaapi
version: 2.4.1
src: https://github.com/intel/intel-vaapi-driver/releases/download/{version}/intel-vaapi-driver-{version}.tar.bz2
depends: [lib32-mesa, lib32-libdrm, intel-vaapi]
---
# Get Package

# Build

export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"
./configure --prefix=/usr --disable-static --libdir=/usr/lib32

make 

# Install

mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
