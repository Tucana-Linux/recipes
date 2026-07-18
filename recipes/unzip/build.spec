---
name: unzip
version: 60
src: https://downloads.sourceforge.net/infozip/unzip{version}.tar.gz
patches:
  - https://www.linuxfromscratch.org/patches/blfs/svn/unzip-6.0-consolidated_fixes-1.patch
---
# Get Package

# Build

make -f unix/Makefile generic 

# Install
make prefix=$PKG_DIR/usr MANDIR=$PKG_DIR/usr/share/man/man1 \
 -f unix/Makefile  install
