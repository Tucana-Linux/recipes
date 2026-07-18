---
name: lib32-libpsl
version: 0.21.5
src: https://github.com/rockdaboot/libpsl/releases/download/{version}/libpsl-{version}.tar.gz
depends: [libpsl, lib32-glibc]
---
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

# Get Package

# Build
sed -i 's/env python/&3/' src/psl-make-dafsa    
./configure --prefix=/usr --disable-static --libdir=/usr/lib32 PYTHON=python3 

make 

# Install
mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32/
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
