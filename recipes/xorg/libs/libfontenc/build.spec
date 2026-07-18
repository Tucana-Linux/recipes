---
name: libfontenc
version: 1.1.9
src: https://www.x.org/pub/individual/lib/libfontenc-{version}.tar.xz
depends: [zlib]
make_depends: [pkgconf, util-macros, xorgproto]
---
# Get Package

# Build

./configure --disable-static --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
  --with-appdefaultdir=/etc/X11/app-defaults --docdir=/usr/share/doc/$PACKAGE

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
