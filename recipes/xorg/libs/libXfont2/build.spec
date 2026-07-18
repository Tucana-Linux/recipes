---
name: libXfont2
version: 2.0.7
src: https://www.x.org/pub/individual/lib/libXfont2-{version}.tar.xz
depends: [freetype2, libfontenc]
---
# Get Package

# Build

./configure --disable-static --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
  --with-appdefaultdir=/etc/X11/app-defaults --docdir=/usr/share/doc/$PACKAGE

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
