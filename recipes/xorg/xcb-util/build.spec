---
name: xcb-util
version: 0.4.1
src: https://xcb.freedesktop.org/dist/xcb-util-{version}.tar.xz
depends: [libxcb]
---
#ARCH_PKG=xcb-util
#ARCH_VAR=pkgver

# Get Package

# Build

./configure --disable-static --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
  --with-appdefaultdir=/etc/X11/app-defaults --docdir=/usr/share/doc/$PACKAGE

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
