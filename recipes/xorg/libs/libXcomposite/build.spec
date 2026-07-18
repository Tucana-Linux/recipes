---
name: libXcomposite
version: 0.4.7
src: https://www.x.org/pub/individual/lib/libXcomposite-{version}.tar.xz
depends: [libXfixes]
---
# Get Package

# Build

./configure --disable-static --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
  --with-appdefaultdir=/etc/X11/app-defaults --docdir=/usr/share/doc/$PACKAGE

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
