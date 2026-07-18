---
name: bc
version: 7.0.3
src: https://github.com/gavinhoward/bc/releases/download/{version}/bc-{version}.tar.xz
---
# Get Package

# Build

CC=gcc ./configure --prefix=/usr -G -O3 -r

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
