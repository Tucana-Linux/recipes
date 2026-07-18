---
name: libmtp
version: 1.1.23
src: https://github.com/libmtp/libmtp/releases/download/v{version}/libmtp-{version}.tar.gz
depends: [libusb]
make_depends: [libusb]
---
#NLFS

# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
