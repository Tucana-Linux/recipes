---
name: dmenu
version: 5.4
src: http://dl.suckless.org/tools/dmenu-{version}.tar.gz
---
# Get Package

# Build

make 

# Install
sudo make DESTDIR=$PKG_DIR PREFIX=/usr install
sudo make install
