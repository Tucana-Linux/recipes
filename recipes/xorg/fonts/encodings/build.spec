---
name: encodings
version: 1.1.0
src: https://www.x.org/pub/individual/font/encodings-{version}.tar.xz
---
# Get Package

# Build

./configure --prefix=/usr --sysconfdir=/etc --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
