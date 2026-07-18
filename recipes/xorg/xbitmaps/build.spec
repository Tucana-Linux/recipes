---
name: xbitmaps
version: 1.1.3
src: https://www.x.org/pub/individual/data/xbitmaps-{version}.tar.xz
depends: [util-macros]
---
# Get Package

# Build

./configure --disable-static --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
  --with-appdefaultdir=/etc/X11/app-defaults --docdir=/usr/share/doc/$PACKAGE

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
