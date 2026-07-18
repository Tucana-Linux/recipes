---
name: libtasn1
version: 4.21.0
src: https://gnu.mirror.constant.com/libtasn1/libtasn1-{version}.tar.gz
---
# Get Package

# Build

./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
