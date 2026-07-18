---
name: libxcb
version: 1.17.0
src: https://xorg.freedesktop.org/archive/individual/lib/libxcb-{version}.tar.xz
depends: [libxau, xcb-proto, libXdmcp]
---
# Get Package

# Build

./configure --prefix=/usr --localstatedir=/var --sysconfdir=/etc --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
