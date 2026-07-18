---
name: lib32-bzip2
version: 1.0.8
src: https://www.sourceware.org/pub/bzip2/bzip2-{version}.tar.gz
depends: [glibc, bzip2]
make_depends: [lib32-glibc, bzip2]
patches:
  - bzip2-1.0.8-install_docs-1.patch
---
# Get Package

# Build

sed -e "s/^CC=.*/CC=gcc -m32/" -i Makefile{,-libbz2_so}
sed -i 's@\(ln -s -f \)$(PREFIX)/bin/@\1@' Makefile
sed -i "s@(PREFIX)/man@(PREFIX)/share/man@g" Makefile
make -f Makefile-libbz2_so
make clean

make 

make 

# Install

install -Dm755 libbz2.so.1.0.8 $PKG_DIR/usr/lib32/libbz2.so.1.0.8
ln -sf libbz2.so.1.0.8 $PKG_DIR/usr/lib32/libbz2.so
ln -sf libbz2.so.1.0.8 $PKG_DIR/usr/lib32/libbz2.so.1
ln -sf libbz2.so.1.0.8 $PKG_DIR/usr/lib32/libbz2.so.1.0
install -Dm644 libbz2.a $PKG_DIR/usr/lib32/libbz2.a

cp -rpv $PKG_DIR/* /
