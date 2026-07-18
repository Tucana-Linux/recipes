---
name: lib32-polkit
version: 127
src: https://github.com/polkit-org/polkit/archive/{version}/polkit-{version}.tar.gz
depends: [polkit, lib32-glib]
---
# Get Package

# Build
export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

mkdir build
cd build

meson --prefix=/usr                 \
      -Dsession_tracking=logind \
      -Dlibs-only=true           \
      --libdir=/usr/lib32 \
      -Dintrospection=false \
      ..         

ninja

# Install
mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
