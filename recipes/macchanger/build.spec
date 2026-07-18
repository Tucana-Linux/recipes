---
name: macchanger
version: 1.7.0
src: https://github.com/alobbs/macchanger/releases/download/{version}/macchanger-{version}.tar.gz
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
