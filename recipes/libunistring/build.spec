---
name: libunistring
version: 1.4.2
src: https://gnu.mirror.constant.com/libunistring/libunistring-{version}.tar.xz
---
# Get Package

# Build

./configure --prefix=/usr    \
            --disable-static \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
