---
name: fdk-aac
version: 2.0.3
src: https://github.com/mstorsjo/fdk-aac/archive/refs/tags/v{version}.tar.gz
---
# Get Package

# Build
autoreconf -fiv
./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
