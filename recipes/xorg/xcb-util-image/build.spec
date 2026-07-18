---
name: xcb-util-image
version: 0.4.1
src: https://xcb.freedesktop.org/dist/xcb-util-image-{version}.tar.xz
depends: [xcb-util]
---
# Get Package

# Build

./configure --disable-static --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
  --with-appdefaultdir=/etc/X11/app-defaults --docdir=/usr/share/doc/$PACKAGE

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
