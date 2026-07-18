---
name: libXrender
version: 0.9.12
src: https://www.x.org/pub/individual/lib/libXrender-{version}.tar.xz
depends: [libX11]
---
# Get Package

# Build

./configure --disable-static --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
  --with-appdefaultdir=/etc/X11/app-defaults --docdir=/usr/share/doc/$PACKAGE

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
