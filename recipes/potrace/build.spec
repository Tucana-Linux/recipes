---
name: potrace
version: 1.16
src: https://potrace.sourceforge.net/download/{version}/potrace-{version}.tar.gz
depends: [zlib]
---
#ARCH_VAR=pkgver
#ARCH_PKG=potrace

# Get Package

# Build

./configure --prefix=/usr --mandir=/usr/share/man --with-libpotrace

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
