---
name: librsync
version: 2.3.4
src: https://github.com/librsync/librsync/releases/download/v{version}/librsync-{version}.tar.gz
depends: [rsync]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
