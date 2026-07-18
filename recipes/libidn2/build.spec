---
name: libidn2
version: 2.3.8
src: https://gnu.mirror.constant.com/libidn/libidn2-{version}.tar.gz
depends: [libunistring]
---
# Get Package

# Build

./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
