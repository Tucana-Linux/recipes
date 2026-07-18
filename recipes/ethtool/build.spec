---
name: ethtool
version: 6.19
src: https://www.kernel.org/pub/software/network/ethtool/ethtool-{version}.tar.xz
depends: [libmnl]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
