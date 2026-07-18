---
name: util-macros
version: 1.20.2
src: https://www.x.org/pub/individual/util/util-macros-{version}.tar.xz
---
# Get Package

# Build

./configure --prefix=/usr --localstatedir=/var --sysconfdir=/etc --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
