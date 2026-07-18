---
name: hwdata
version: 0.406
src: https://github.com/vcrhonek/hwdata/archive/refs/tags/v{version}.tar.gz
---
# Get Package

# Build

./configure --prefix=/usr --disable-blacklist

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
