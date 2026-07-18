---
name: libcroco
version: 0.6.13
src: https://download.gnome.org/sources/libcroco/0.6/libcroco-{version}.tar.xz
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
