---
name: xcb-proto
version: 1.17.0
src: https://xorg.freedesktop.org/archive/individual/proto/xcb-proto-{version}.tar.xz
---
# Get Package

# Build
export PYTHON=python3

./configure --prefix=/usr --localstatedir=/var --sysconfdir=/etc --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
