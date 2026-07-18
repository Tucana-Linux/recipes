---
name: zip
version: 30
src: https://downloads.sourceforge.net/infozip/zip{version}.tar.gz
---
# Get Package

# Build

make -f unix/Makefile generic_gcc 

# Install
make prefix=$PKG_DIR/usr MANDIR=/usr/share/man/man1 -f unix/Makefile install
make prefix=/usr MANDIR=/usr/share/man/man1 -f unix/Makefile install
