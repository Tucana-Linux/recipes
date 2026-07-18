---
name: lib32-pipewire
version: 1.6.3
src: https://github.com/PipeWire/pipewire/archive/{version}/pipewire-{version}.tar.gz
depends: [pipewire, lib32-dbus, lib32-alsa-lib]
---
# Get Package

# Build
export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

mkdir build
cd build

meson --prefix=/usr --buildtype=release -Dsession-managers= --libdir=/usr/lib32 -Dsdl2=disabled ..

ninja

# Install
mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
