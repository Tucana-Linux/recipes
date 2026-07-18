---
name: m4
version: 1.4.21
src: https://gnu.mirror.constant.com/m4/m4-{version}.tar.xz
depends: [bash]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
