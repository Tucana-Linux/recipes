---
name: libuv
version: 1.52.1
src: https://dist.libuv.org/dist/v{version}/libuv-v{version}.tar.gz
---
# Get Package

# Build

sh autogen.sh  
./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
