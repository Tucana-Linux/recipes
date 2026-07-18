---
name: libXcursor
version: 1.2.3
src: https://www.x.org/pub/individual/lib/libXcursor-{version}.tar.xz
depends: [libXfixes, libXrender]
---
# Get Package

# Build

./configure --disable-static --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
  --with-appdefaultdir=/etc/X11/app-defaults --docdir=/usr/share/doc/$PACKAGE

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
