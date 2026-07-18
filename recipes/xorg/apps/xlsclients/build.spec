---
name: xlsclients
version: 1.1.5
src: https://www.x.org/pub/individual/app/xlsclients-{version}.tar.xz
depends: [libxcb]
---
# Get Package

# Build

./configure --disable-static --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
  --with-appdefaultdir=/etc/X11/app-defaults --docdir=/usr/share/doc/$PACKAGE

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
