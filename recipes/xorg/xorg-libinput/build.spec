---
name: xorg-libinput
version: 1.5.0
src: https://www.x.org/pub/individual/driver/xf86-input-libinput-{version}.tar.xz
depends: [libinput, xorg-server]
---
# Get Package

# Build

./configure --prefix=/usr --localstatedir=/var --sysconfdir=/etc --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
