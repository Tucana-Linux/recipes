---
name: htop
version: 3.5.0
src: https://github.com/htop-dev/htop/releases/download/{version}/htop-{version}.tar.xz
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
