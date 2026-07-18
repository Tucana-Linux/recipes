---
name: libxau
version: 1.0.12
src: https://www.x.org/pub/individual/lib/libXau-{version}.tar.xz
depends: [xorgproto]
---
# Get Package

# Build

./configure --prefix=/usr --localstatedir=/var --sysconfdir=/etc --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
