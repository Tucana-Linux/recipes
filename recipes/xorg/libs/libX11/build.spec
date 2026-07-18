---
name: libX11
version: 1.8.13
src: https://www.x.org/pub/individual/lib/libX11-{version}.tar.xz
depends: [libxcb, xorgproto]
make_depends: [util-macros, xtrans]
---
# Get Package

# Build

./configure --disable-static --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
  --with-appdefaultdir=/etc/X11/app-defaults --docdir=/usr/share/doc/$PACKAGE

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
