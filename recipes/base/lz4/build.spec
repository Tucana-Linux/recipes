---
name: lz4
version: 1.10.0
src: https://github.com/lz4/lz4/archive/refs/tags/v{version}.tar.gz
---
# Get Package

# Build

make 

# Install
sudo make PREFIX=/usr DESTDIR=$PKG_DIR install
sudo make PREFIX=/usr install
