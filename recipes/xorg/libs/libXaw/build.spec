---
name: libXaw
version: 1.0.16
src: https://www.x.org/pub/individual/lib/libXaw-{version}.tar.xz
depends: [glibc]
---
# Get Package

# Build

./configure --disable-static --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
  --with-appdefaultdir=/etc/X11/app-defaults --docdir=/usr/share/doc/$PACKAGE

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
