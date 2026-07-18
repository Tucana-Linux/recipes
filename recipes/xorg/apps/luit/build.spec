---
name: luit
version: 1.1.1
src: https://www.x.org/pub/individual/app/luit-{version}.tar.gz
---
# Get Package

# Build
sed -i -e "/D_XOPEN/s/5/6/" configure
./configure --disable-static --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
  --with-appdefaultdir=/etc/X11/app-defaults --docdir=/usr/share/doc/$PACKAGE

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
