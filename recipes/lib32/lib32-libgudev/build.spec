---
name: lib32-libgudev
version: 238
src: https://download.gnome.org/sources/libgudev/{version}/libgudev-{version}.tar.xz
depends: [lib32-glib, libgudev]
---
# Get Package

# Build

export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release   --libdir=/usr/lib32 -Dintrospection=disabled -Dvapi=disabled ..

ninja

# Install
mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
