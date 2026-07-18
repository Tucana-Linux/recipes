---
name: lib32-vkd3d
version: 1.19
src: https://dl.winehq.org/vkd3d/source/vkd3d-{version}.tar.xz
depends: [vkd3d, lib32-libgcc]
make_depends: [perl-json]
---
# Get Package

# Build
export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

./configure --prefix=/usr  --libdir=/usr/lib32

make 

# Install
mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
