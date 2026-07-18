---
name: font-ibm-type1
version: 1.0.4
src: https://www.x.org/pub/individual/font/font-ibm-type1-{version}.tar.xz
---
# Get Package

# Build

./configure --prefix=/usr --sysconfdir=/etc --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
