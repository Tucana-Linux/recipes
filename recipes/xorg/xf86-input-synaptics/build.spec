---
name: xf86-input-synaptics
version: 1.10.0
src: https://www.x.org/pub/individual/driver/xf86-input-synaptics-{version}.tar.xz
depends: [libevdev]
---
# Get Package

# Build

./configure --prefix=/usr --localstatedir=/var --sysconfdir=/etc --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
