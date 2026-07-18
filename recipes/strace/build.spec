---
name: strace
version: 6.19
src: https://github.com/strace/strace/releases/download/v{version}/strace-{version}.tar.xz
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
