---
name: font-alias
version: 1.0.6
src: https://www.x.org/pub/individual/font/font-alias-{version}.tar.xz
---
# Get Package

# Build

./configure --prefix=/usr --sysconfdir=/etc --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
