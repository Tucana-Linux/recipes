---
name: gavl
version: 1.4.0
src: https://downloads.sourceforge.net/gmerlin/gavl-{version}.tar.gz
depends: [libpng]
---
# Get Package

# Build

sed -i "/stdio/a #include <string.h>" src/fill_test.c
LIBS=-lm                         \
./configure --prefix=/usr        \
            --without-doxygen    \
            --with-cpuflags=none \
            --docdir=/usr/share/doc/gavl

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
