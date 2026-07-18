---
name: libusb
version: 1.0.29
src: https://github.com/libusb/libusb/releases/download/v{version}/libusb-{version}.tar.bz2
depends: [glibc]
---
# Get Package

# Build

./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
