---
name: imlib2
version: 1.12.6
src: https://downloads.sourceforge.net/enlightenment/imlib2-{version}.tar.xz
depends: [xorg-libs]
---
#ARCH_PKG=imlib2
#ARCH_VAR=pkgver

# Get Package

# Build

./configure --prefix=/usr 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
