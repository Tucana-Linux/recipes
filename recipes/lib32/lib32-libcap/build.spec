---
name: lib32-libcap
version: 2.78
src: https://www.kernel.org/pub/linux/libs/security/linux-privs/libcap2/libcap-{version}.tar.xz
depends: [lib32-glibc, libcap]
make_depends: [glibc]
---
# Get Package

# Build

sed -i '/install -m.*STA/d' libcap/Makefile

make  GOLANG=no prefix=/usr   RAISE_SETFCAP=no  lib=lib32 CC="gcc -m32"  

# Install
make  GOLANG=no DESTDIR=$PWD/DESTDIR prefix=/usr lib=lib32 CC="gcc -m32"  RAISE_SETFCAP=no install
mkdir -p $PKG_DIR/usr/lib32
sed -e "s|^libdir=.*|libdir=/usr/lib32|" -i DESTDIR/usr/lib32/pkgconfig/lib{cap,psx}.pc
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
