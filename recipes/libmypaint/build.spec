---
name: libmypaint
version: 1.6.1
src: https://github.com/mypaint/libmypaint/releases/download/v{version}/libmypaint-{version}.tar.xz
depends: [glib, json-c]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
