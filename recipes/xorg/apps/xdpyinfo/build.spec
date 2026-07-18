---
name: xdpyinfo
version: 1.4.0
src: https://www.x.org/pub/individual/app/xdpyinfo-{version}.tar.xz
---
# Get Package

# Build

./configure --disable-static --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
  --with-appdefaultdir=/etc/X11/app-defaults --docdir=/usr/share/doc/$PACKAGE

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
