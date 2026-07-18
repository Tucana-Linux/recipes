---
name: xterm
version: 407
src: https://invisible-mirror.net/archives/xterm/xterm-{version}.tgz
depends: [luit, base-fonts, xorg-server, xorg-apps]
---
# Get Package

# Build

./configure --prefix=/usr --localstatedir=/var --sysconfdir=/etc --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
