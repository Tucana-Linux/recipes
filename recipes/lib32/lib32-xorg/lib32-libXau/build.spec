---
name: lib32-libxau
version: 1.0.11
src: https://www.x.org/pub/individual/lib/libXau-{version}.tar.xz
depends: [libxau, lib32-glibc]
---
# Get Package
export CFLAGS+="-m32"
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

# Build

./configure --prefix=/usr --localstatedir=/var --sysconfdir=/etc --disable-static  --libdir=/usr/lib32

make 

# Install
mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
