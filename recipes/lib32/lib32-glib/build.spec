---
name: lib32-glib
version: 2.88.0
src: https://download.gnome.org/sources/glib/2.88/glib-{version}.tar.xz
depends: [glib, lib32-pcre2, lib32-libffi, lib32-util-linux, lib32-zlib]
---
export CC="gcc -m32"
export CXX="gcc -m32"
export CFLAGS+="-mstackrealign" 
export CXXFLAGS+="-mstackrealign"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"
# Get Package

# Build
mkdir build
cd build

meson setup --prefix=/usr       \
      --buildtype=release \
      -Dman=false          \
      -Dglib_debug=disabled \
      -Dselinux=disabled \
      -Dintrospection=disabled \
      -Dsysprof=disabled \
      -Dgtk_doc=false \
       --libdir=/usr/lib32 \
      ..     

ninja

# Install
mkdir -p $PKG_DIR/usr/lib32
mkdir -p $PKG_DIR/usr/bin
DESTDIR=$PWD/DESTDIR ninja install

cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
cp -Rv DESTDIR/usr/bin/gio-querymodules $PKG_DIR/usr/bin/gio-querymodules-32

rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
