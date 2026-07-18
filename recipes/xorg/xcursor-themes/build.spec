---
name: xcursor-themes
version: 1.0.7
src: https://www.x.org/pub/individual/data/xcursor-themes-{version}.tar.xz
depends: [xorg-apps]
---
# Get Package

# Build

./configure --prefix=/usr --localstatedir=/var --sysconfdir=/etc --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
