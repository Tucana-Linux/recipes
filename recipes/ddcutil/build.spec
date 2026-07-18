---
name: ddcutil
version: 2.2.6
src: https://github.com/rockowitz/ddcutil/archive/v{version}/ddcutil-{version}.tar.gz
depends: [glib, i2c-tools, libusb, libdrm, jansson]
---
# Get Package

# Build
NOCONFIGURE=1 ./autogen.sh
./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
