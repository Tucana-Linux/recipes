---
name: openbox
version: 3.6.1
src: http://openbox.org/dist/openbox/openbox-{version}.tar.gz
depends: [pango, xorg, dbus, imlib2, imagemagick, librsvg]
---
#ARCH_PKG=openbox
#ARCH_VAR=pkgver

# Get Package

# Build

2to3-3.11 -w data/autostart/openbox-xdg-autostart &&
sed 's/python/python3/' -i data/autostart/openbox-xdg-autostart

./configure --prefix=/usr     \
            --sysconfdir=/etc \
            --disable-static  \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
