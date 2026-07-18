---
name: lib32-at-spi2-core
version: 2.60.0
src: https://download.gnome.org/sources/at-spi2-core/2.60/at-spi2-core-{version}.tar.xz
depends: [lib32-dbus, lib32-glib, lib32-libX11, lib32-systemd, at-spi2-core]
---
# Get Package

# Build

export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

mkdir build
cd build

meson --prefix=/usr       \
      --buildtype=release \
      -Dintrospection=disabled \
      --libdir=/usr/lib32 \
       ..

ninja

# Install
mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
