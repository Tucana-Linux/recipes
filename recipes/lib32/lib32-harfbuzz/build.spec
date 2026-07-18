---
name: lib32-harfbuzz
version: 14.1.0
src: https://github.com/harfbuzz/harfbuzz/releases/download/{version}/harfbuzz-{version}.tar.xz
depends: [harfbuzz, lib32-glib]
---
# Get Package

# Build

mkdir build
cd build

# Cross Compile Definitions
export CC="gcc -m32"
export CXX="g++ -m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"

meson --prefix=/usr        \
      --buildtype=release  \
      -Dgraphite2=disabled \
      -Dcairo=disabled \
      -Dintrospection=disabled \
      --libdir=/usr/lib32 \

ninja

# Install
mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
