---
name: xcb-util-cursor
version: 0.1.6
src: https://xcb.freedesktop.org/dist/xcb-util-cursor-{version}.tar.xz
depends: [xcb-util-renderutil, xcb-util]
make_depends: [xcb-util-renderutil]
---
# Get Package

# Build

./configure --disable-static --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
  --with-appdefaultdir=/etc/X11/app-defaults --docdir=/usr/share/doc/$PACKAGE

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
