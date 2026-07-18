---
name: libtirpc
version: 1.3.7
src: https://downloads.sourceforge.net/libtirpc/libtirpc-{version}.tar.bz2
depends: [glibc, mitkrb]
---
#ARCH_PKG=libtirpc
#ARCH_VAR=pkgver

# Get Package

# Build

./configure --prefix=/usr                                   \
            --sysconfdir=/etc                               \
            --disable-static                                \
            --disable-gssapi

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
