---
name: lib32-dbus
version: 1.16.2
src: https://dbus.freedesktop.org/releases/dbus/dbus-{version}.tar.xz
depends: [dbus, lib32-glibc, lib32-systemd, expat]
make_depends: [systemd]
---
# Get Package

# Build

export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release --libdir=/usr/lib32 ..

ninja

# Install

mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
