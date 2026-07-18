---
name: xinit
version: 1.4.4
src: https://www.x.org/pub/individual/app/xinit-{version}.tar.xz
depends: [xorg-server, xorg-libs]
---
# Get Package

# Build

./configure --prefix=/usr --localstatedir=/var --sysconfdir=/etc --disable-static --with-xinitdir=/etc/X11/app-defaults 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
