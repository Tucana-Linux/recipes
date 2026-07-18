---
name: lib32-icu
version: 77.1
src: https://github.com/unicode-org/icu/releases/download/release-{major}-1/icu4c-77_1-src.tgz
depends: [lib32-libgcc, icu]
make_depends: [python, clang]
---
REFORMAT=$(echo $PKG_VER | sed 's/\./_/g')

# Get Package

# Build

export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"
cd source
./configure --prefix=/usr --libdir=/usr/lib32 --host=i686-pc-linux-gnu --disable-clang

make 

# Install

mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
