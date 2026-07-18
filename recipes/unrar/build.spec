---
name: unrar
version: 7.2.5
src: https://www.rarlab.com/rar/unrarsrc-{version}.tar.gz
depends: [libgcc]
---
#ARCH_PKG=unrar
#ARCH_VAR=pkgver

# Get Package

# Build

make -f makefile 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
