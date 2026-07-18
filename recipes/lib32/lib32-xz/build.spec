---
name: lib32-xz
version: 5.8.3
src: https://github.com/tukaani-project/xz/releases/download/v{version}/xz-{version}.tar.xz
depends: [lib32-glibc, xz]
---
# Get Package

# Build
CC="gcc -m32" ./configure \
    --host=i686-pc-linux-gnu      \
    --prefix=/usr                 \
    --libdir=/usr/lib32           \
    --disable-static

make 

# Install
mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
