---
name: iw
version: 6.17
src: https://www.kernel.org/pub/software/network/iw/iw-{version}.tar.xz
depends: [linux-tucana]
---
# Get Package

# Build

sed -i "/INSTALL.*gz/s/.gz//" Makefile

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
