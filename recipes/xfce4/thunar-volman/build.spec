---
name: thunar-volman
version: 4.20.0
src: https://archive.xfce.org/src/xfce/thunar-volman/4.20/thunar-volman-{version}.tar.bz2
depends: [exo, libgudev, libnotify, gvfs]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
