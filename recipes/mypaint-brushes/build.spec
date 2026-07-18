---
name: mypaint-brushes
version: 2.0.2
src: https://github.com/mypaint/mypaint-brushes/releases/download/v{version}/mypaint-brushes-{version}.tar.xz
depends: [libmypaint]
---
#HOLD_TUCANA

# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
