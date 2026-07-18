---
name: libXxf86dga
version: 1.1.7
src: https://www.x.org/pub/individual/lib/libXxf86dga-{version}.tar.xz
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
