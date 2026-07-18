---
name: googletest
version: 1.17.0
src: https://github.com/google/googletest/archive/refs/tags/v{version}.tar.gz
depends: [zlib, libusb, ncurses]
---
#NLFS

# Get Package

# Build
mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
