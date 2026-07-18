---
name: liburing
version: 2.14
src: https://github.com/axboe/liburing/archive/refs/tags/liburing-{version}.tar.gz
---
# Get Package

# Build

./configure --prefix=/usr 

# Install
sudo  make DESTDIR=$PKG_DIR install
sudo make install
