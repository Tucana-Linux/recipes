---
name: xorg-evdev
version: 2.11.0
src: https://www.x.org/pub/individual/driver/xf86-input-evdev-{version}.tar.xz
depends: [libevdev, mtdev, xorg-server]
---
# Get Package

# Build

./configure --disable-static --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
  --with-appdefaultdir=/etc/X11/app-defaults --docdir=/usr/share/doc/$PACKAGE

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
