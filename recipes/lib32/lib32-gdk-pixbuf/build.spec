---
name: lib32-gdk-pixbuf
version: 2.42.12
src: https://download.gnome.org/sources/gdk-pixbuf/2.42/gdk-pixbuf-{version}.tar.xz
depends: [gdk-pixbuf, lib32-glib, lib32-libjpeg-turbo, lib32-libpng]
---
# Get Package

# Build

export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

mkdir build
cd build

meson setup --prefix=/usr --libdir=/usr/lib32 -Dintrospection=disabled ..

ninja

# Install
mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /

sudo
