---
name: lib32-libdrm
version: 2.4.131
src: https://dri.freedesktop.org/libdrm/libdrm-{version}.tar.xz
depends: [lib32-xorg-libs, libdrm]
---
# Get Package

# Build

export CFLAGS+=" -m32" 
export CXXFLAGS+=" -m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"
mkdir build
cd build

meson --prefix=/usr \
      --buildtype=release   \
      -Dudev=true           \
      -Dvalgrind=disabled \
      --libdir=/usr/lib32

ninja

# Install
mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
