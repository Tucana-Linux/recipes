---
name: lib32-fontconfig
version: 2.16.0
src: https://www.freedesktop.org/software/fontconfig/release/fontconfig-{version}.tar.xz
depends: [lib32-expat, lib32-freetype2, fontconfig]
---
# Get Package

export CC='gcc -m32'
export CXX='g++ -m32'
export PKG_CONFIG=i686-pc-linux-gnu-pkg-config

# Build

./configure --prefix=/usr        \
	    --sysconfdir=/etc    \
	    --localstatedir=/var \
	    --disable-docs       \
	    --libdir=/usr/lib32

make 

# Install
mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
