---
name: lib32-libunwind
version: 1.8.3
src: https://github.com/libunwind/libunwind/releases/download/v{version}/libunwind-{version}.tar.gz
depends: [lib32-glibc, libunwind]
---
# Get Package

# Build

export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"
sed -i '/func.s/s/s//' tests/Gtest-nomalloc.c

./configure --prefix=/usr --disable-static  --libdir=/usr/lib32 --host=i686-pc-linux-gnu

make 

# Install
mkdir -p $PKG_DIR/usr/lib32
mkdir -p $PKG_DIR/usr/include
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
cp -Rv DESTDIR/usr/include/libunwind-x86.h $PKG_DIR/usr/include
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
