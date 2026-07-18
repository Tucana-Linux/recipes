---
name: less
version: 692
src: https://www.greenwoodsoftware.com/less/less-{version}.tar.gz
---
#ARCH_PKG=less
#ARCH_VAR=pkgver

# Get Package

# Build

./configure --prefix=/usr --sysconfdir=/etc

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
