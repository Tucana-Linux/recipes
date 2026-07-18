---
name: lib32-libpng
version: 1.6.57
src: https://downloads.sourceforge.net/libpng/libpng-{version}.tar.xz
depends: [libpng, lib32-zlib]
extra_src:
  - https://downloads.sourceforge.net/sourceforge/libpng-apng/libpng-$PKG_VER-apng.patch.gz
---
# Get Package
export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"

# Build

gzip -cd ../libpng-$PKG_VER-apng.patch.gz | patch -p1

./configure --prefix=/usr --disable-static  --libdir=/usr/lib32

make 

# Install
mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
