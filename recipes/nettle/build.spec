---
name: nettle
version: 4.0
src: https://gnu.mirror.constant.com/nettle/nettle-{version}.tar.gz
---
# Get Package

# Build

./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
