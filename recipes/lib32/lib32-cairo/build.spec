---
name: lib32-cairo
version: 1.18.4
src: https://www.cairographics.org/releases/cairo-{version}.tar.xz
depends: [cairo, lib32-pixman, lib32-libpng, lib32-fontconfig, lib32-glib, lib32-xorg-libs]
---
# Get Package

# Build

export CFLAGS+="-m32"
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"
mkdir build
cd build
meson setup --prefix=/usr    \
            --buildtype=release \
	    --libdir=/usr/lib32 \
	    ..

ninja

# Install
mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
