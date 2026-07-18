---
name: sed
version: 4.9
src: https://gnu.mirror.constant.com/sed/sed-{version}.tar.xz
depends: [glibc]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
