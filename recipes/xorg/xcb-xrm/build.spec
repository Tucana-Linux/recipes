---
name: xcb-xrm
version: 1.3
src: https://github.com/Airblader/xcb-util-xrm/releases/download/v{version}/xcb-util-xrm-{version}.tar.gz
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
