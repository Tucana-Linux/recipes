---
name: lib32-libvdpau
version: 1.5
src: https://gitlab.freedesktop.org/vdpau/libvdpau/-/archive/{version}/libvdpau-{version}.tar.bz2
depends: [libvdpau, lib32-mesa, lib32-xorg-libs]
---
# Get Package

# Build
export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

mkdir build
cd build

meson --prefix=/usr --libdir=/usr/lib32 ..

ninja

# Install
mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
