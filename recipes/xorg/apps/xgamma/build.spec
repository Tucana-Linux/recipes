---
name: xgamma
version: 1.0.8
src: https://www.x.org/pub/individual/app/xgamma-{version}.tar.xz
depends: [libX11, libXxf86vm]
---
# Get Package

# Build

./configure --disable-static --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
  --with-appdefaultdir=/etc/X11/app-defaults --docdir=/usr/share/doc/$PACKAGE

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
