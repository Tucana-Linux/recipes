---
name: twm
version: 1.0.13.1
src: https://www.x.org/pub/individual/app/twm-{version}.tar.xz
depends: [xorg-server, fbdev, base-fonts]
---
# Get Package

# Build

sed -i -e '/^rcdir =/s,^\(rcdir = \).*,\1/etc/X11/app-defaults,' src/Makefile.in
./configure --prefix=/usr --localstatedir=/var --sysconfdir=/etc --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
