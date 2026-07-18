---
name: libva-utils
version: 2.23.0
src: https://github.com/intel/libva-utils/releases/download/{version}/libva-utils-{version}.tar.bz2
depends: [libva]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
