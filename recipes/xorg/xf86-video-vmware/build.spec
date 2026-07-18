---
name: xf86-video-vmware
version: 13.4.0
src: https://www.x.org/pub/individual/driver/xf86-video-vmware-{version}.tar.xz
depends: [xorg-server]
---
# Get Package

# Build

./configure --prefix=/usr --localstatedir=/var --sysconfdir=/etc --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
