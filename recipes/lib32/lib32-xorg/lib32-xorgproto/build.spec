---
name: lib32-xorgproto
version: 2024.1
src: https://xorg.freedesktop.org/archive/individual/proto/xorgproto-{version}.tar.xz
depends: [lib32-util-macros]
---
# Get Package

# Build

mkdir build
cd build
meson setup --prefix=/usr -Dlegacy=true --libdir=/usr/lib32 .. 

# Install
mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
