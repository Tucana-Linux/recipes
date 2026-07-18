---
name: libXmu
version: 1.3.1
src: https://www.x.org/pub/individual/lib/libXmu-{version}.tar.xz
depends: [libXext, libXt]
---
# Get Package

# Build

./configure --disable-static --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
  --with-appdefaultdir=/etc/X11/app-defaults --docdir=/usr/share/doc/$PACKAGE

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
