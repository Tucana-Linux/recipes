---
name: libspiro
version: 20240903
src: https://github.com/fontforge/libspiro/releases/download/{version}/libspiro-dist-{version}.tar.gz
---
# Get Package

# Build

./configure --prefix=/usr --sysconfdir=/etc --localstatedir=/var

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
