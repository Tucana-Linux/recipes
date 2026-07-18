---
name: xfce4-dev-tools
version: 4.21.0
src: http://archive.xfce.org/src/xfce/xfce4-dev-tools/4.21/xfce4-dev-tools-{version}.tar.bz2
depends: [glib]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
