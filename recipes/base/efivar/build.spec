---
name: efivar
version: 39
src: https://github.com/rhboot/efivar/archive/refs/tags/{version}.tar.gz
depends: [glibc]
make_depends: [mandoc]
---
# Get Package

# Build

sed '/prep :/a\\ttouch prep' -i src/Makefile
sed '/sys\/mount\.h/d' -i src/util.h
sed '/unistd\.h/a#include <sys/mount.h>' -i src/gpt.c src/linux.c

make 

# Install
sudo make DESTDIR=$PKG_DIR  LIBDIR=/usr/lib install
sudo make  LIBDIR=/usr/lib  install
