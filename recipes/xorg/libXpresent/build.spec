---
name: libXpresent
version: 1.0.2
src: https://xorg.freedesktop.org/archive/individual/lib/libXpresent-{version}.tar.xz
depends: [xorg]
---
# Get Package

# Build

./configure --disable-static --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
  --with-appdefaultdir=/etc/X11/app-defaults --docdir=/usr/share/doc/$PACKAGE

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
