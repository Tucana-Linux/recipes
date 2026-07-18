---
name: lib32-pango
version: 1.56.4
src: https://download.gnome.org/sources/pango/1.56/pango-{version}.tar.xz
depends: [lib32-cairo, lib32-fontconfig, lib32-freetype2, lib32-fribidi, lib32-glib, pango]
---
# Get Package

# Build

export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

mkdir build
cd build

meson --prefix=/usr --buildtype=release --wrap-mode=nofallback --libdir=/usr/lib32 -Dintrospection=disabled .. 

ninja

# Install
mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
