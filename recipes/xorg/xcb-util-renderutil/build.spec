---
name: xcb-util-renderutil
version: 0.3.10
src: https://xcb.freedesktop.org/dist/xcb-util-renderutil-{version}.tar.xz
depends: [libxcb]
---
# Get Package

# Build

./configure --disable-static --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
  --with-appdefaultdir=/etc/X11/app-defaults --docdir=/usr/share/doc/$PACKAGE

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
