---
name: lib32-libvpx
version: 1.16.0
src: https://github.com/webmproject/libvpx/archive/v{version}/libvpx-{version}.tar.gz
depends: [lib32-libgcc, libvpx]
make_depends: [nasm, yasm, which]
---
# Get Package

# Build

export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

sed -i 's/cp -p/cp/' build/make/Makefile

mkdir libvpx-build            &&
cd    libvpx-build            &&

../configure --prefix=/usr    \
             --enable-shared  \
             --disable-static \
	     --libdir=/usr/lib32

make 

# Install

mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
