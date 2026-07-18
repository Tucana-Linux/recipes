---
name: which
version: 2.23
src: https://gnu.mirror.constant.com/which/which-{version}.tar.gz
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
