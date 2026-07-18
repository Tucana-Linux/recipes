---
name: lib32-libglvnd
version: 1.7.0
src: https://gitlab.freedesktop.org/glvnd/libglvnd/-/archive/v{version}/libglvnd-v{version}.tar.gz
depends: [lib32-xorg-libs, libglvnd]
---
# Get Package

# Build

mkdir build
cd build

export CC+="gcc -m32" 
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

meson setup --prefix=/usr --buildtype=release -Dgles1=false --libdir=/usr/lib32

ninja

# Install
mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
