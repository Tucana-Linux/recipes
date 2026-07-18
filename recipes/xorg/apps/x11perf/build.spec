---
name: x11perf
version: 1.6.1
src: https://www.x.org/pub/individual/app/x11perf-{version}.tar.gz
depends: [fontconfig, glibc, libX11, libXext, libXft, libXmu, libXrender]
---
# Get Package

# Build

./configure --disable-static --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
  --with-appdefaultdir=/etc/X11/app-defaults --docdir=/usr/share/doc/$PACKAGE

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
