---
name: a52dec
version: 0.8.0
src: https://distfiles.adelielinux.org/source/a52dec/a52dec-{version}.tar.gz
depends: [glibc]
---
# Get Package

# Build

./configure --prefix=/usr \
            --mandir=/usr/share/man \
            --enable-shared \
            --disable-static \
            CFLAGS="${CFLAGS:--g -O2} $([ $(uname -m) = x86_64 ] && echo -fPIC)"

make 

# Install
sudo make DESTDIR=$PKG_DIR install
cp liba52/a52_internal.h $PKG_DIR/usr/include/a52dec
cp -rpv $PKG_DIR/* /
